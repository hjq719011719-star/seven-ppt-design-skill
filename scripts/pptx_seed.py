"""List, inspect or fill the editable starters shipped with this skill."""

import argparse
import io
import json
import posixpath
import re
from pathlib import Path
from xml.dom import minidom
from xml.parsers.expat import ExpatError
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]
DRAWING = "http://schemas.openxmlformats.org/drawingml/2006/main"
PRESENTATION = "http://schemas.openxmlformats.org/presentationml/2006/main"
RELATIONSHIP = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE = "http://schemas.openxmlformats.org/package/2006/relationships"
FIELD = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")


def template_index():
    return json.loads((ROOT / "references/templates.json").read_text(encoding="utf-8"))


def select_source(name):
    if any(item["id"] == name for item in template_index()):
        return ROOT / "assets" / f"{name}.pptx"
    return Path(name)


def slide_documents(archive):
    rels = minidom.parseString(archive.read("ppt/_rels/presentation.xml.rels"))
    targets = {
        node.getAttribute("Id"): node.getAttribute("Target")
        for node in rels.getElementsByTagNameNS(PACKAGE, "Relationship")
    }
    presentation = minidom.parseString(archive.read("ppt/presentation.xml"))
    for slide in presentation.getElementsByTagNameNS(PRESENTATION, "sldId"):
        target = targets[slide.getAttributeNS(RELATIONSHIP, "id")]
        part = target.lstrip("/") if target.startswith("/") else posixpath.normpath("ppt/" + target)
        yield part, minidom.parseString(archive.read(part))


def text_nodes(document):
    for element in document.getElementsByTagNameNS(DRAWING, "t"):
        if element.firstChild and element.firstChild.nodeType == element.TEXT_NODE:
            yield element.firstChild


def inspect(path):
    with ZipFile(path) as archive:
        slides = list(slide_documents(archive))
        for index, (_, doc) in enumerate(slides, start=1):
            visible = [node.data for node in text_nodes(doc) if node.data.strip()]
            print(f"[{index}] {' | '.join(visible)}")
        fields = {name for _, doc in slides for node in text_nodes(doc) for name in FIELD.findall(node.data)}
        print(f"共 {len(slides)} 页")
        print("待填字段：" + ("、".join(sorted(fields)) if fields else "无"))


def fill(source, data, output):
    values = json.loads(data.read_text(encoding="utf-8"))
    if not isinstance(values, dict) or any(
        not isinstance(value, str) or not value.strip()
        or any(ch in value for ch in ("\n", "\r", "{{", "}}"))
        or any(ord(ch) < 32 and ch != "\t" for ch in value)
        for value in values.values()
    ):
        raise ValueError("每个字段都需要一个非空、没有占位符的单行字符串。")
    changed = {}
    used = set()
    missing = set()
    package = io.BytesIO()
    with ZipFile(source) as original:
        for name, doc in slide_documents(original):
            matches = set()
            for node in text_nodes(doc):
                matches.update(FIELD.findall(node.data))
                node.data = FIELD.sub(lambda match: values.get(match[1], match[0]), node.data)
            missing.update(matches - values.keys())
            used.update(matches & values.keys())
            if matches:
                changed[name] = doc.toxml(encoding="UTF-8")
        if missing:
            raise ValueError("缺少字段：" + "、".join(sorted(missing)))
        unused = values.keys() - used
        if unused:
            raise ValueError("模板无对应字段：" + "、".join(sorted(unused)))
        if not changed:
            raise ValueError("未找到待填字段。请使用仓库样张或在自有 PPT 中添加字段。")
        with ZipFile(package, "w") as result:
            for entry in original.infolist():
                result.writestr(entry, changed[entry.filename] if entry.filename in changed else original.read(entry))
    with ZipFile(package) as result:
        bad_entry = result.testzip()
        if bad_entry:
            raise ValueError("PPTX 部件校验失败：" + bad_entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as destination:
        destination.write(package.getbuffer())
    print(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    commands.add_parser("list")
    inspect_command = commands.add_parser("inspect")
    inspect_command.add_argument("template", help="模板 ID 或 PPTX 路径")
    fill_command = commands.add_parser("fill")
    fill_command.add_argument("template", help="模板 ID 或 PPTX 路径")
    fill_command.add_argument("values", type=Path)
    fill_command.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.mode == "list":
            for item in template_index():
                print(f'{item["id"]:<16} {item["name"]}  {item["use"]}')
        elif args.mode == "inspect":
            inspect(select_source(args.template))
        else:
            fill(select_source(args.template), args.values, args.output)
    except (OSError, KeyError, ValueError, BadZipFile, ExpatError) as error:
        parser.exit(1, f"错误：{error}\n")


if __name__ == "__main__":
    main()
