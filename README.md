# ScratchCpp

A scratch-like block editor for C/C++ — and Verilog/SystemVerilog, Python, JavaScript and Shell — with extensible, customizable blocks.

# Block Editor

A browser-based block editor for learning C/C++ and other languages. Beginners click or drag ready-made code blocks (variables, loops, `printf`, `cout`, math functions, string handling…) into a syntax-highlighted editor instead of typing everything from scratch. C and C++ are supported side by side, and the toolbar language menu also switches the same editor to Verilog, Python, JavaScript, Shell or plain text (the code is kept; only highlighting, block palette and indent rules change).

No installation, no build step — just open `docs/ScratchCpp.html` in a browser, or use the online demo below.

# Demo

All pages are served from `docs/` at https://kite8800.github.io/ScratchCpp/:

- C/C++: [English](https://kite8800.github.io/ScratchCpp/ScratchCpp.html?lang=en) · [中文](https://kite8800.github.io/ScratchCpp/ScratchCpp.html?lang=zh)
- Root entry (C/C++ default): [English](https://kite8800.github.io/ScratchCpp/?lang=en) · [中文](https://kite8800.github.io/ScratchCpp/?lang=zh)

# Other Languages

## Verilog / VerilogA / VerilogAMS

- English: https://kite8800.github.io/ScratchCpp/ScratchVerilog.html?lang=en
- Chinese: https://kite8800.github.io/ScratchCpp/ScratchVerilog.html?lang=zh

## Python

- English: https://kite8800.github.io/ScratchCpp/ScratchPython.html?lang=en
- Chinese: https://kite8800.github.io/ScratchCpp/ScratchPython.html?lang=zh

## JavaScript / Shell / Text

There are no separate default pages for these languages: open any editor page above and pick JavaScript, Shell or Text from the toolbar language dropdown.

## Why this exists

Writing C/C++ from scratch is intimidating for beginners — one missing semicolon or bracket and nothing compiles. This editor lets learners assemble programs by dragging blocks, while still allowing them to type and edit code directly. Blocks are organized by category, split into C / C++ / custom subgroups, and cover the common cases (declarations, control flow, IO, math, strings).

## Features

- **Multi-language editor** — one editor for Verilog, C/C++, Python, JavaScript, Shell and plain text, with per-language syntax highlighting, block palettes, file extensions and indent rules.
- **Block palette** — the C/C++ core palette has 7 categories / 134 blocks, each with `none` / `c` / `cpp` subgroups plus optional custom subgroups. Built-in palettes are also included for Verilog (10 categories / 129 blocks), Python (10 / 147), JavaScript (11 / 206) and Shell (11 / 314), and many extension sets live under `docs/blocks/`. Click to insert at the current line, drag to insert at a specific position.
- **Editor** — syntax highlighting (Prism.js, bundled locally in `docs/vendor/prism`, works offline), smart indent, auto-indent, find & replace, undo/redo, code folding, optional line numbers, adjustable font size, dark/light theme.
- **Block tooltips** — hover a block to see its description (Chinese/English when the block data provides `desc` / `desc_i18n`).
- **Two insert modes** — `Line` (insert at line start, keep indent) or `Exp` (insert at cursor as an expression, optional semicolon stripping).
- **C vs C++** — the "Omit std:: prefix" checkbox strips `std::` from C++ block labels and inserted code; existing code in the editor is not modified.
- **Configurable** — add, edit, delete, reorder blocks and categories; custom icon per block; import/export the whole config as JSON; merge-import; restore defaults. Persisted in browser storage (IndexedDB by default, with localStorage fallback).
- **Files** — open and save source files with language-specific extensions (e.g. `.c/.cpp/.h/.hpp/.cc`, `.py`, `.js`, `.v/.va/.vams/.sv`, `.sh`, `.txt`), save with the title as the filename, clipboard import/export with fallback.
- **Run (online)** — run Python, C++ and JavaScript from the toolbar (Ctrl+Enter); results open in a new tab. Requires network access; other languages show a notice.
- **Toolbar modes & scaling** — full / compact / ultra-compact toolbar layouts and a 90% UI scale.
- **Zero font dependencies** — icons are inline SVG.

## Getting Started

Open `docs/ScratchCpp.html` (or `docs/ScratchVerilog.html` / `docs/ScratchPython.html`) in a modern browser (Chrome, Edge, Firefox, Safari). Prism.js and its language grammars are bundled under `docs/vendor/prism`, so highlighting works offline; only the optional Run feature needs network access.

----

# 积木 C/C++ 编辑器

一个面向 C/C++ 初学者的浏览器端积木式代码编辑器，同时也支持 Verilog/SystemVerilog、Python、JavaScript、Shell 和纯文本。初学者不用从零敲代码，而是把现成的代码积木（变量、循环、`printf`、`cout`、数学函数、字符串处理……）点击或拖进带语法高亮的编辑器。同时支持 C 和 C++；工具栏的编辑语言下拉框可在同一编辑器内切换语言，代码会保留，只切换高亮、积木面板和缩进规则。

无需安装、无需构建，直接用浏览器打开 `docs/ScratchCpp.html`，或访问下方在线演示。

## 在线演示

所有页面都发布自 `docs/` 目录，站点根路径为 https://kite8800.github.io/ScratchCpp/ ：

- C/C++：[英文](https://kite8800.github.io/ScratchCpp/ScratchCpp.html?lang=en) · [中文](https://kite8800.github.io/ScratchCpp/ScratchCpp.html?lang=zh)
- 根入口（默认 C/C++）：[英文](https://kite8800.github.io/ScratchCpp/?lang=en) · [中文](https://kite8800.github.io/ScratchCpp/?lang=zh)

## 其他语言

### Verilog / VerilogA / VerilogAMS

- 英文：https://kite8800.github.io/ScratchCpp/ScratchVerilog.html?lang=en
- 中文：https://kite8800.github.io/ScratchCpp/ScratchVerilog.html?lang=zh

### Python

- 英文：https://kite8800.github.io/ScratchCpp/ScratchPython.html?lang=en
- 中文：https://kite8800.github.io/ScratchCpp/ScratchPython.html?lang=zh

### JavaScript / Shell / 纯文本

这三种语言没有单独的默认页面：打开任意一个编辑器页面，在工具栏的编辑语言下拉框中选择 JavaScript、Shell 或 Text 即可。

## 为什么做这个

手写 C/C++ 对初学者很不友好——漏一个分号或括号就编译不过。这个编辑器让学习者通过拖积木拼出程序，同时保留直接手写和修改代码的能力。积木按分类组织，拆分为 C / C++ / 自定义子类别，覆盖常见场景（声明、控制流、IO、数学、字符串）。

## 功能

- **多语言编辑器** — 同一编辑器支持 Verilog、C/C++、Python、JavaScript、Shell 和纯文本，各自拥有语法高亮、积木面板、文件扩展名和缩进规则。
- **积木面板** — C/C++ 核心面板共 7 个分类 / 134 个积木，每个分类含 `none` / `c` / `cpp` 子类别，可追加自定义子类别；内置面板还包含 Verilog（10 类 / 129 个）、Python（10 类 / 147 个）、JavaScript（11 类 / 206 个）、Shell（11 类 / 314 个），更多扩展积木集见 `docs/blocks/`。点击插入到当前行，拖拽插入到指定位置。
- **编辑器** — 语法高亮（Prism.js 已内置于 `docs/vendor/prism`，离线可用）、智能缩进、自动缩进、查找替换、撤销重做、代码折叠、可选行号、可调字号、深浅主题切换。
- **积木悬停说明** — 鼠标悬停积木时显示功能说明（积木数据提供 `desc` / `desc_i18n` 时显示中英文说明）。
- **两种插入模式** — `Line`（插入到行首，保留缩进）或 `Exp`（插入到光标处作为表达式，可选去末尾分号）。
- **C 与 C++** — 勾选「省略 std:: 前缀」后，C++ 积木的显示文字和插入代码会去掉 `std::` 前缀，不影响编辑器中已有的代码。
- **可配置** — 增删改序积木和分类；每个积木可自定义图标；整套配置导入导出 JSON、增量合并、恢复默认。持久化在浏览器存储中（默认 IndexedDB，不可用时回退 localStorage）。
- **文件** — 按语言支持打开和保存源码文件（如 `.c/.cpp/.h/.hpp/.cc`、`.py`、`.js`、`.v/.va/.vams/.sv`、`.sh`、`.txt`），用标题作为文件名保存，剪贴板导入导出带兜底。
- **运行（在线）** — 工具栏可运行 Python、C++ 和 JavaScript 代码（Ctrl+Enter），结果在新标签页打开；需要网络，其他语言会提示暂不支持。
- **工具栏模式与缩放** — 支持完整 / 精简 / 超精简工具栏布局，以及整体 90% 界面缩放。
- **零字体依赖** — 图标全部内联 SVG。

## 快速开始

用现代浏览器（Chrome、Edge、Firefox、Safari）打开 `docs/ScratchCpp.html`（或 `docs/ScratchVerilog.html`、`docs/ScratchPython.html`）。Prism.js 及各语言语法文件已放在 `docs/vendor/prism`，离线也能正常高亮；只有可选的「运行」功能需要联网。

----

# Customized Block

It is easy to add custom blocks for Arduino, LLM, algorithm contests and more.

**Block library** (published from `docs/blocks/`):

- Block gallery (browse, search, filter and copy all blocks offline): https://kite8800.github.io/ScratchCpp/blocks/blocks.html
- Block reference (HTML): https://kite8800.github.io/ScratchCpp/blocks/README_blocks.html
- Block reference (Markdown): https://kite8800.github.io/ScratchCpp/blocks/README_blocks.md
- Source directory: https://github.com/kite8800/ScratchCpp/tree/main/docs/blocks

You can use AI to generate custom blocks easily. Reference prompt templates:

- C/C++: https://kite8800.github.io/ScratchCpp/blocks/scratchcpp_block_json_ai_prompt.txt
- Verilog: https://kite8800.github.io/ScratchCpp/blocks/scratchverilog_block_json_ai_prompt.txt
- Python: https://kite8800.github.io/ScratchCpp/blocks/scratchpython_block_json_ai_prompt.txt
- JavaScript: https://kite8800.github.io/ScratchCpp/blocks/scratchjavascript_block_json_ai_prompt.txt
- Shell has no dedicated prompt yet; reuse the JavaScript prompt structure with Shell syntax and subgroups.

## Block Configuration

Blocks are stored as a JSON array of categories:

```json
[
  {
    "id": "cat-var",
    "category": "Variables",
    "category_i18n": { "zh": "变量" },
    "icon": "database",
    "collapsed": false,
    "subgroups": {
      "none": [
        {
          "id": "v-int",
          "icon": "hashtag",
          "label": "int x = 10;",
          "code": "int x = 10;",
          "mode": "line",
          "desc": "Declare an int variable x initialized to 10.",
          "desc_i18n": { "zh": "声明整型变量 x，初始值为 10。" }
        }
      ],
      "c": [],
      "cpp": []
    }
  }
]
```

**Category** — `id`, `category`, optional `category_i18n` (`{ "zh": "变量" }`), `icon`, `collapsed`, `subgroups`. For C/C++ data, `subgroups` must contain `none` / `c` / `cpp` (can be empty arrays); additional keys become custom subgroups. Other languages use their own required keys (Verilog `none` / `v` / `va`, Python `none` / `py`, JavaScript and Shell `none`).

**Block** — `id`, `icon`, `label`, `code`, `mode`, `desc`, `desc_i18n`.
- `mode: "line"` — insert at the start of the current line, preserve indentation.
- `mode: "exp"` — insert at the cursor as an expression (labelled `Exp` in the UI).
- `desc` — English tooltip description (single line); `desc_i18n` — `{ "zh": "..." }` Chinese description. Both are shown on hover and recommended/required for newly generated blocks.

**C++ `std::` prefix** — write `std::` directly in `code` / `label`. When the "Omit std:: prefix" checkbox is enabled, the editor strips `std::` from block labels and inserted code; the old `{{STD}}` placeholder is already expanded in the bundled data and is no longer needed.

**Import / export** — the block palette menu can export the whole configuration as `blocks-config-<timestamp>.json` and import it back either as an overwrite or as a merge (matched by category `category` and block `label`).

**Icons** (no `fa-` prefix): `cube` `folder` `database` `code` `code-branch` `terminal` `calculator` `font` `file-import` `star` `bolt` `tools` `hashtag` `list` `equals` `plus` `minus` `times` `divide` `percent` `play` `print` `keyboard` `search` `link` `cut` `copy` `comment` `exchange-alt` `sign-out-alt` `globe` `arrow-up` `arrow-down` `arrow-right` `location-arrow` `cubes` `square-root-alt` `circle` `wave-square` `chart-line` `absolute` `superscript` `exclamation-triangle` `quote-left` `ruler-horizontal` `balance-scale` `file-signature` `stop` `forward` `redo`

----

# 定制积木

非常容易扩展和定制积木模块，当前已有的扩展积木涵盖 Arduino、VerilogAMS/SystemVerilog、算法竞赛、LLM 语言模型、PyTorch 等。

**积木库**（发布自 `docs/blocks/`）：

- 积木图鉴（离线浏览、搜索、筛选、一键复制全部积木）：https://kite8800.github.io/ScratchCpp/blocks/blocks.html
- 积木说明文档（HTML 阅读版）：https://kite8800.github.io/ScratchCpp/blocks/README_blocks.html
- 积木说明文档（Markdown）：https://kite8800.github.io/ScratchCpp/blocks/README_blocks.md
- 源码目录：https://github.com/kite8800/ScratchCpp/tree/main/docs/blocks

扩展可以用 AI 自动生成，参考的提示词文件：

- C/C++：https://kite8800.github.io/ScratchCpp/blocks/scratchcpp_block_json_ai_prompt.txt
- Verilog：https://kite8800.github.io/ScratchCpp/blocks/scratchverilog_block_json_ai_prompt.txt
- Python：https://kite8800.github.io/ScratchCpp/blocks/scratchpython_block_json_ai_prompt.txt
- JavaScript：https://kite8800.github.io/ScratchCpp/blocks/scratchjavascript_block_json_ai_prompt.txt
- Shell 暂无专用提示词，可复用 JavaScript 提示词的结构，改为 Shell 语法与子分组约定。

## 积木配置格式

积木存为分类数组的 JSON：

```json
[
  {
    "id": "cat-var",
    "category": "Variables",
    "category_i18n": { "zh": "变量" },
    "icon": "database",
    "collapsed": false,
    "subgroups": {
      "none": [
        {
          "id": "v-int",
          "icon": "hashtag",
          "label": "int x = 10;",
          "code": "int x = 10;",
          "mode": "line",
          "desc": "Declare an int variable x initialized to 10.",
          "desc_i18n": { "zh": "声明整型变量 x，初始值为 10。" }
        }
      ],
      "c": [],
      "cpp": []
    }
  }
]
```

**分类** — `id`、`category`、可选的 `category_i18n`（`{ "zh": "变量" }`）、`icon`、`collapsed`、`subgroups`。C/C++ 数据的 `subgroups` 必须含 `none` / `c` / `cpp`（可为空数组），追加的键成为自定义子类别；其他语言有各自的约定键（Verilog 用 `none` / `v` / `va`，Python 用 `none` / `py`，JavaScript 和 Shell 用 `none`）。

**积木** — `id`、`icon`、`label`、`code`、`mode`、`desc`、`desc_i18n`。
- `mode: "line"` — 插入到当前行行首，保留缩进。
- `mode: "exp"` — 插入到光标处作为表达式（UI 中叫 `Exp`）。
- `desc` — 英文悬停说明（单行）；`desc_i18n` — 中文悬停说明（`{ "zh": "..." }`）。新生成的积木建议/要求同时提供两者。

**C++ `std::` 前缀** — 在 `code` / `label` 里直接写 `std::`。勾选「省略 std:: 前缀」后，编辑器会去掉积木显示文字和插入代码中的 `std::`，不影响已有代码；旧版 `{{STD}}` 占位符已在内置数据中展开，不再需要。

**导入 / 导出** — 积木面板菜单可把整套配置导出为 `blocks-config-<时间戳>.json`，再导入时可选择覆盖导入或增量合并（按分类 `category` 和积木 `label` 匹配）。

**图标**（不带 `fa-` 前缀）：`cube` `folder` `database` `code` `code-branch` `terminal` `calculator` `font` `file-import` `star` `bolt` `tools` `hashtag` `list` `equals` `plus` `minus` `times` `divide` `percent` `play` `print` `keyboard` `search` `link` `cut` `copy` `comment` `exchange-alt` `sign-out-alt` `globe` `arrow-up` `arrow-down` `arrow-right` `location-arrow` `cubes` `square-root-alt` `circle` `wave-square` `chart-line` `absolute` `superscript` `exclamation-triangle` `quote-left` `ruler-horizontal` `balance-scale` `file-signature` `stop` `forward` `redo`
