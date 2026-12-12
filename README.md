# seven PPT design skill

把教案、方案草稿、数据或现有 PPT 变成一份可继续改字、换图、更新数据的 PowerPoint。先按场景选版，再用一页样张确定方向。

## 选一套开始

| 模板 | 常用场景 | 下载可编辑样张 |
| --- | --- | --- |
| 深蓝经纬 | 项目进展、设计复盘、A/B 实验 | [PowerPoint](assets/blue-meridians.pptx) |
| 红黑序曲 | 峰会、品牌活动、议程和行程 | [PowerPoint](assets/red-overture.pptx) |
| 紫幕未来 | 科技发布、趋势报告、年度总结 | [PowerPoint](assets/future-stage.pptx) |
| 赛场回响 | 体育 IP、赞助方案、营销路径 | [PowerPoint](assets/sport-echo.pptx) |
| 绿野新境 | 农业规划、产业方案、阶段目标 | [PowerPoint](assets/field-notes.pptx) |

每套公开样张包含 16:9 封面和一页内容页。两页均为可编辑文本与形状。模板索引也列出可据此扩展的页面。已有自己的完整模板时，可以提供路径，让 Skill 保留其中的版式。详见 [模板复用](references/workflow.md#使用自己的模板)。

## 模板预览

按参考文档中的顺序展示，每套各 4 张。

### 深蓝经纬

![深蓝经纬的四页版式预览](previews/blue-meridians.webp)

### 红黑序曲

![红黑序曲的四页版式预览](previews/red-overture.webp)

### 紫幕未来

![紫幕未来的四页版式预览](previews/future-stage.webp)

### 赛场回响

![赛场回响的四页版式预览](previews/sport-echo.webp)

### 绿野新境

![绿野新境的四页版式预览](previews/field-notes.webp)

## 让数据和进度一眼可读

先确认这一页要说明的关系，再选择大号指标、并排对照或时间轴。改版时保留数据口径，把两版放在一起检查视觉主次和可编辑性。[查看视觉表达规则](references/workflow.md#视觉表达与校对)

## 第一次怎么用

从 GitHub 仓库下载 ZIP 或克隆，然后解压。最短路径是在 Codex 中打开这个目录，发给 Agent：

> 请读取这个项目的 SKILL.md。用「深蓝经纬」把我接下来上传的项目材料做成可编辑的 16:9 PPT。听众是项目组和负责人。先给一页样张，保留数据口径与来源，最后另存 PPTX。

要在不同 Codex 项目里复用，可以把完整的 `seven-ppt-design-skill` 目录放进 `~/.agents/skills/`，在提示中用 `$seven-ppt-design-skill` 调用。也可把它放进特定项目的 `.agents/skills/`。其他可读取本地文件的 Agent 可从 `SKILL.md` 开始。参见 [Codex Skills 文档](https://learn.chatgpt.com/docs/build-skills)。

从零基础实操课开始，可以复制 [第一条试用指令](examples/first-deck.md)。

## 不用 Agent，先试填一份

需要 Python 3.9 或更新版本，脚本使用标准库。在仓库根目录执行：

```bash
python3 scripts/pptx_seed.py list
python3 scripts/pptx_seed.py fill blue-meridians examples/demo-values.json output/第一份课件.pptx
python3 scripts/pptx_seed.py inspect output/第一份课件.pptx
```

在 PowerPoint 或 LibreOffice 中打开输出，能看到填入标题「社团招新海报入门」的 2 页 PPT。需要更多页面、图片或原生图表时，使用 Skill 的制作流程或在 PowerPoint 中继续编辑。

## 仓库结构

```text
seven-ppt-design-skill/
├── SKILL.md              Agent 的选版、制作和验收入口
├── references/           模板索引和场景流程
├── assets/               5 套原创可编辑样张
├── previews/             五套参考模板的预览图
├── examples/             首次调用及示例输入
└── scripts/              模板查询和文本字段填充
```

工作流和仓库原创样张采用 [MIT 许可证](LICENSE)。参考模板的预览图与导入的外部 PPT、照片、字体和品牌素材遵循各自的许可。上手说明的组织方式和「先看样张再选风格」流程参考了 [Frontend Slides](https://github.com/zarazhangrui/frontend-slides)。样张方向对比、参照拆解和逐页设计检查参考了 [Huashu Design](https://github.com/alchaincyf/huashu-design)。
