# 论文精读方法 · Paper Reading Methods

**v0.6.0**

## 怎样验证阅读中产生的想法

如果能更早看见遥控器滑落，就能及时取消放置吗？[SuperSONIC 案例拆解](skills/paper-reading-methods/references/supersonic-case.md)沿一次取放追踪目标、指令和验收。换一篇论文对照时，先看另一个系统在哪一步能做出不同选择，再检查评价方式能否对齐。

[独立实验指南](skills/paper-reading-methods/references/independent-experiments.md)从竞争解释出发，给出配对干预、基线复核、反例和改判方法。可复制[研究记录模板](skills/paper-reading-methods/assets/research-check.md)，或在仓库根目录运行下面的[合成时序实验](skills/paper-reading-methods/scripts/timing_check.py)。仅使用 Python 3 标准库，读取笔记无需运行脚本。

```bash
python3 skills/paper-reading-methods/scripts/timing_check.py
```

四种条件下各枚举 400 个事件时点。试着在命令末尾加上 `--deadline-ms 100`，观察缩短窗口如何改变结果。数字只描述合成时钟，原笔记的机器人与模型实验另见正文。

> 请参考 SuperSONIC 的写法，选目标论文里的一个任务贯穿全文。在决定结果的步骤引入另一篇工作，说明替换后谁接手、哪些条件不同。针对我提出的想法，设计一项能区分两种解释的最小实验，写清什么结果会让我改变判断。

## 五篇 Markdown 精读笔记

[UHC](skills/paper-reading-methods/examples/uhc.md) · [RoboTTT](skills/paper-reading-methods/examples/robottt.md) · [RLinf](skills/paper-reading-methods/examples/rlinf.md) · [π1](skills/paper-reading-methods/examples/pi1.md) · [SuperSONIC](skills/paper-reading-methods/examples/supersonic.md)

[案例目录](skills/paper-reading-methods/examples/README.md)按阅读问题标出推荐章节。五篇正文与插图随技能一起安装，离线阅读时请保留同目录的 `media/`。读 SuperSONIC 时，可以从一次遥控器取放跟到控制器接口，再看笔记如何区分论文结果与独立实验。

[π1 双手交接案例](skills/paper-reading-methods/references/pi1-case.md)用一次操作对照同系列论文的差异。[提纲指南](skills/paper-reading-methods/references/outline-guide.md)展示 RLinf、π1 和 SuperSONIC 如何按问题调整篇幅，章节可随问题调整。

想把笔记写得更自然，可参考[段落改写示例](skills/paper-reading-methods/references/clear-prose.md)，沿一个场景读图，用实验数字讲清实际差别。

**适用于不同 AI Agent 的论文精读技能与笔记模板。** 从研究问题出发，沿架构图拆解模块，解释关键公式，再把训练、推理与实验证据连起来。默认中文，支持按要求切换语言。

> An agent-independent skill for close reading of research papers: problem → mechanism → evidence. Includes reusable Markdown and HTML/CSS templates. No account, MCP server, API key, or model-specific runtime is required for reading the materials.

## 快速开始：任何能读文件的 Agent

下载本仓库，或克隆：

```bash
git clone https://github.com/123tthh/paper-reading-methods.git
cd paper-reading-methods
```

把下面的要求发给 Agent，并提供目标论文：

```text
请先读取 skills/paper-reading-methods/SKILL.md，并按其中的相对路径读取
references/method-guide.md、references/outline-guide.md、references/format-guide.md 和 references/figures-and-tables.md。
用这套方法精读我提供的论文，用一个具体案例贯穿全文，按核心问题灵活分章，有直接前作时比较继承与改动，
解释模块、公式、训练与推理流程，实际插入论文关键原图、原表并逐项解读。
未读到的内容明确标为未核实。请输出中文 HTML 笔记并检查渲染。
```

如果 Agent 不能访问本地文件，将上述五个 Markdown 文件及任务涉及的案例文件连同目标论文作为附件提供；没有附件功能时按顺序粘贴其内容。需要视觉输出时同时提供 HTML 与 CSS 模板。只给一个 GitHub 链接不保证 Agent 会读取所有文件。

## 支持技能目录的 Agent

核心目录采用 [Agent Skills 格式](https://agentskills.io/specification)，可以整体复制 `skills/paper-reading-methods/` 到目标 Agent 官方文档指定的技能目录。必须保留 `references/` 和 `assets/`，不能只复制 `SKILL.md`。

**Claude Code（本地项目）**：在目标项目根目录创建 `.claude/skills/`，把完整的 `paper-reading-methods/` 技能目录复制进去，形成 `.claude/skills/paper-reading-methods/SKILL.md`；在该项目会话中输入 `/paper-reading-methods` 或直接提出精读请求。目录及调用方式依据 [Claude Code 官方文档](https://code.claude.com/docs/en/skills)。不要覆盖已有同名技能，先比较差异。

**Codex**：保留 `.codex-plugin/plugin.json` 与技能的 `agents/openai.yaml` 作为可选适配信息。支持本地插件的宿主可使用仓库根目录；仅支持技能目录的宿主使用完整技能目录，具体安装入口以该宿主版本为准。也可以使用上面的手动读取方式。

**Cursor、Gemini CLI、其他 Agent 或聊天模型**：可使用手动读取/附件方式；原生技能安装路径因产品和版本而异，参见 [兼容与能力说明](docs/compatibility.md)。本仓库不承诺未经实测的原生自动加载。

## 精读与排版规则

章节按问题和证据安排。可以按研究背景、方法论、实验和结论展开，也可以把消融放在对应机制旁，回到开篇案例收束。局部提问直接回答。

- 背景：已有能力、具体困难和设计回应。
- 方法：总体接口、模块数据流、变量与公式、训练和推理全流程。
- 实验：主张、设置与对照、结果、原文出处和结论边界。
- 样式：蓝色编号与深色标题、浅灰加粗表头、正文等宽表格、变量居中与定义列表、绿色摘要/红色重点/紫色概念/橙色导读、公式独立居中。

HTML 模板可离线打开，样例公式使用 MathML 并保留 LaTeX 源码；它不是任意 LaTeX 的自动转换器。纯 Markdown 保留内容结构，无法保证字体、颜色、表格宽度或垂直对齐。

## 文件入口

| 文件 | 用途 |
|---|---|
| [SKILL.md](skills/paper-reading-methods/SKILL.md) | Agent 的核心执行说明 |
| [方法手册](skills/paper-reading-methods/references/method-guide.md) | 背景、模块、公式、流程与证据的讲解方法 |
| [格式规范](skills/paper-reading-methods/references/format-guide.md) | 标题、表格、说明块、图片和公式 |
| [HTML 模板](skills/paper-reading-methods/assets/paper-note-template.html) · [CSS](skills/paper-reading-methods/assets/paper-note-style.css) | 下载后放在同一目录，浏览器打开 HTML |
| [Markdown 模板](skills/paper-reading-methods/assets/paper-note-template.md) | 结构骨架 |
| [提示词示例](examples/prompts.md) | 完整精读、公式追问和笔记修订 |
| [飞书适配](skills/paper-reading-methods/references/feishu-formatting.md) | 可选的富文本操作与验收说明 |
| [来源与公开范围](skills/paper-reading-methods/references/source-map.md) | 方法来源、补充约定和授权边界 |

## 版本与验证

当前版本为 **0.6.0**。自 0.2.0 起，将原有本地插件整理为平台无关的技能包，去除私人知识库依赖与会话记录，保留可选宿主配置。发布前检查文件引用、JSON 配置、技能元数据和公开内容。未在所有 Agent 中逐一运行，不将格式兼容视为端到端验证。阅读方法不需要外部服务；读取网络论文、PDF、编辑云端文档和渲染复杂公式取决于宿主能力。

## License

[MIT](LICENSE)。可使用、修改与分发本仓库的方法说明、模板和配置，遵守许可证中的署名与许可保留要求。示例笔记、论文图表和第三方材料的权利归各自权利人，详见[案例目录](skills/paper-reading-methods/examples/README.md)。


### 行内数学与方法论讲解规范

物理量、变量和带单位数值在正文、表格、图注及色块中均使用 LaTeX 并实际渲染；独立公式居中，行内公式随句排版。方法论按理解断点分布红色重点讲解块、紫色概念解释块，覆盖预备知识、关键机制和训练/部署衔接。模板和验收清单已同步。

### 论文原图与原表（0.2.2 规则更新）

完整精读实际插入论文关键原图、原表，并在相邻正文逐项解释：架构图讲模块和箭头；结果图讲坐标轴、图例与趋势；原表讲行列、指标方向、关键数值比较和结论边界。原表支持清晰截图或忠实转录；自制汇总表不能替代原表。只写编号、图注、链接或占位不算完成。附[提取、插入与验收规范](skills/paper-reading-methods/references/figures-and-tables.md)，Markdown/HTML 模板与富文本文档检查同步更新。

### 表格宽度硬性要求

**每张表格的宽度必须等于正文内容区宽度，左右边界同时对齐。** 包括变量表、流程表、论文原表和结果表，两列或短内容也不能缩窄。执行时先确定正文边界，再设置总宽与列宽，逐张查看、修正并保存后复核；不能只拉宽外框、只写 `width:100%` 或只检查第一张。纯 Markdown 无法保证宽度时明确说明，不声称已完成等宽排版。
