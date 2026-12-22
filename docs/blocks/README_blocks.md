# Scratch 积木库说明（README_blocks）

本目录保存 ScratchVerilog、ScratchCpp、ScratchPython、ScratchJavaScript 和 ScratchShell 五种编辑器的积木定义、扩展积木集、AI 生成提示词与配套说明。

- 可视化浏览：打开 [blocks.html](./blocks.html)，可离线按语言、积木集、分类浏览全部积木，支持搜索、`line` / `exp` 筛选与一键复制代码。
- HTML 阅读版：打开 [README_blocks.html](./README_blocks.html)，由 `md2html.bat` 从本文件生成，支持目录跳转、深色主题、表格滚动与代码复制。
- 数据统计口径：按各 JSON 分类下 `subgroups` 对象中各子分组的积木数组长度统计；同一套积木的不同语言版本、旧版本备份和时间戳副本只计一次。
- 当前规模：**5 种编辑器、16 套积木集（5 套核心 + 11 套扩展）、176 个分类、2550 个积木**。

## 目录

- [1. 快速开始](#sec-quickstart)
- [2. 语言与积木总览](#sec-overview)
- [3. 各语言积木详解](#sec-languages)
  - [3.1 ScratchVerilog](#sec-verilog)
  - [3.2 ScratchCpp](#sec-cpp)
  - [3.3 ScratchPython](#sec-python)
  - [3.4 ScratchJavaScript](#sec-javascript)
  - [3.5 ScratchShell](#sec-shell)
- [4. 归档、重复与辅助文件](#sec-archive)
- [5. 积木 JSON 格式说明](#sec-schema)
  - [5.1 顶层结构](#sec-schema-top)
  - [5.2 分类对象](#sec-schema-category)
  - [5.3 子分组 subgroups](#sec-schema-subgroups)
  - [5.4 积木对象](#sec-schema-block)
  - [5.5 mode 插入模式](#sec-schema-mode)
  - [5.6 图标 icon](#sec-schema-icon)
  - [5.7 字符串、缩进与各语言差异](#sec-schema-conventions)
  - [5.8 最小示例](#sec-schema-example)
  - [5.9 兼容性与校验](#sec-schema-compat)
- [6. 使用 AI 生成积木](#sec-ai)
  - [6.1 生成流程](#sec-ai-flow)
  - [6.2 提示词文件](#sec-ai-prompts)
  - [6.3 需求描述模板](#sec-ai-template)
  - [6.4 生成后检查清单](#sec-ai-checklist)
  - [6.5 导入编辑器与入库](#sec-ai-import)
- [7. 维护说明](#sec-maintenance)

<a id="sec-quickstart"></a>
## 1. 快速开始

| 我想…… | 去哪里 |
|---|---|
| 浏览全部积木、搜索、复制代码 | 打开 [blocks.html](./blocks.html) |
| 找到某种语言的积木 JSON | 看 [第 3 节](#sec-languages) 对应的语言小节 |
| 把积木导入编辑器 | 编辑器积木面板菜单 →「导入积木配置」→ 选择 JSON 文件（支持覆盖导入 / 增量导入） |
| 用 AI 生成新积木 | 看 [第 6 节](#sec-ai) |
| 了解 JSON 字段含义 | 看 [第 5 节](#sec-schema) |
| 查看旧版、副本或拼音辅助数据 | 看 [第 4 节](#sec-archive) |

<a id="sec-overview"></a>
## 2. 语言与积木总览

| 语言（编辑器） | 核心积木 | 扩展积木 | 合计积木 |
|---|---|---|---:|
| Verilog（ScratchVerilog） | 10 类 / 129 个 | SystemVerilog：20 类 / 187 个 | 316 |
| C++（ScratchCpp） | 7 类 / 134 个 | C++、STL、GTK 2.3.4、竞赛编程、Arduino：52 类 / 771 个 | 905 |
| Python（ScratchPython） | 10 类 / 147 个 | AI 应用、LLM 应用、LLM 算法、PyTorch：55 类 / 662 个 | 809 |
| JavaScript（ScratchJavaScript） | 11 类 / 206 个 | — | 206 |
| Shell（ScratchShell） | 11 类 / 314 个 | — | 314 |
| **合计** | **49 类 / 930 个** | **11 套 / 127 类 / 1620 个** | **2550** |

说明：

- 扩展积木主要是可插入编辑器的代码片段，不等同于完整程序；使用时应根据目标语言和所用库补齐上下文、依赖与初始化代码。
- 当前 Verilog、C++（i18n 版）、Python、JavaScript 的核心积木和 PyTorch 扩展全部带 `desc` / `desc_i18n.zh` 悬停说明；其余历史扩展 JSON 未配置说明字段，编辑器兼容缺省（不弹提示）。新生成的数据应按第 5、6 节要求补齐。
- 不计入统计的旧版、副本和辅助文件见 [第 4 节](#sec-archive)。

<a id="sec-languages"></a>
## 3. 各语言积木详解

<a id="sec-verilog"></a>
### 3.1 ScratchVerilog

Verilog 积木包含一套核心语言积木和一套 SystemVerilog 扩展。两者都按 `none`（通用）/ `v`（数字 Verilog）/ `va`（Verilog-AMS 模拟）划分类型；部分历史分类省略了内容为空的子分组键，导入时由编辑器自动补齐。

#### 核心积木

| 文件 | 分类数 | 积木数 | 分类构成（积木数） |
|---|---:|---:|---|
| [scratchverilog_blocks_i18n.json](./scratchverilog_blocks_i18n.json) | 10 | 129 | Directives / Preprocessor / 指令 / 预处理（10）、Module / Port / 模块 / 端口（14）、Always / Initial（10）、Analog Block / 模拟块（7）、Control / 控制（13）、Assign / 赋值（11）、Operators / Expressions / 运算符 / 表达式（24）、Math / Analog Functions / 数学 / 模拟函数（24）、System Tasks / 系统任务（12）、Testbench / 测试平台（4） |

每个积木带 `desc` 与 `desc_i18n.zh`，分类带 `category_i18n.zh`。

#### 扩展积木：SystemVerilog

| 文件 | 分类数 | 积木数 | 分类构成（积木数） |
|---|---:|---:|---|
| [scratchverilog_sv_json_20261106_4e986c.json](./scratchverilog_sv_json_20261106_4e986c.json) | 20 | 187 | SV File and Preprocessor（7）、SV Package and Import（4）、SV Data Declaration（13）、SV Module and Interface（5）、SV Port and Connection（6）、SV Procedural Block（6）、SV Statement and Control Flow（17）、SV Task and Function（4）、SV Class and OOP（11）、SV Assertion and Coverage（9）、SV Generate and Parameterization（5）、SV Expression and Operator（28）、SV System Function（14）、SV DPI and External（4）、SV UVM Base（11）、SV UVM Component（9）、SV UVM Sequence（9）、SV UVM Config and Factory（7）、SV UVM TLM（7）、SV UVM Phase（11） |

覆盖 RTL 编写、验证和 UVM 常用结构；该扩展文件未配置 `desc` 悬停说明。

<a id="sec-cpp"></a>
### 3.2 ScratchCpp

C++ 积木包含一套核心 C/C++ 积木和六套扩展积木。核心与多数扩展使用 `none` / `c` / `cpp` 子分组，GTK 与 Arduino 扩展另用自定义子分组。

#### 核心积木

同一套核心积木提供三个文本版本，**不重复计入**统计：

| 文件 | 说明 |
|---|---|
| [scratchcpp_blocks_en.json](./scratchcpp_blocks_en.json) | 英文文本版，7 类 / 134 个积木 |
| [scratchcpp_blocks_zh.json](./scratchcpp_blocks_zh.json) | 中文文本版，7 类 / 134 个积木 |
| [scratchcpp_blocks_i18n.json](./scratchcpp_blocks_i18n.json) | 中英 i18n 版，7 类 / 134 个积木；每个积木带 `desc` / `desc_i18n.zh` |

核心分类构成：Includes / Preprocessor / 头文件 / 预处理（25）、Functions / 函数（15）、Variables / 变量（25）、Control Flow / 控制流（14）、Common Functions / 常用函数（10）、Math / 数学（27）、Strings / 字符串（18）。

#### 扩展积木

| 文件 | 分类数 | 积木数 | 定位 | 分类构成（积木数） |
|---|---:|---:|---|---|
| [scratchcpp_cpp_json_20261102_d7972f.json](./scratchcpp_cpp_json_20261102_d7972f.json) | 12 | 98 | C++ 基础语法 | C++ Preprocessor（8）、C++ Namespace（2）、C++ Type（9）、C++ Global Variable（5）、C++ Function（12）、C++ Class（11）、C++ Main（2）、C++ Statement（16）、C++ Control（12）、C++ Pointer Reference（10）、C++ IO（8）、C++ Exception（3） |
| [scratchcpp_cppstl_json_20261102_5b5104.json](./scratchcpp_cppstl_json_20261102_5b5104.json) | 13 | 137 | STL 容器与算法 | STL Vector（17）、STL String（14）、STL Map（11）、STL Set（10）、STL Stack Queue（17）、STL Deque List（12）、STL Unordered（7）、STL Bitset（6）、STL Binary Search（7）、STL Algorithm（13）、STL Permutation（2）、STL Iterator（9）、STL Utility（12） |
| [scratchcpp_gtk234_json_20261102_61c367.json](./scratchcpp_gtk234_json_20261102_61c367.json) | 9 | 322 | GTK 2.3.4 界面开发 | GTK Init（22）、GTK Window（34）、GTK Widget（75）、GTK Layout（49）、GTK Menu Toolbar（30）、GTK Text Tree（34）、GTK Signal（19）、GTK Dialog（27）、GTK Misc（32）；子分组另含 `gtk2` / `gtk3` / `gtk4` |
| [scratchcpp_ol_json_20261102_535ba7.json](./scratchcpp_ol_json_20261102_535ba7.json) | 9 | 102 | 竞赛编程常用模板 | OI Template（8）、OI Fast IO（9）、OI Bit Operation（15）、OI Math（16）、OI DP（7）、OI Graph（8）、OI Data Structure（17）、OI String（11）、OI Trick（11） |
| [scratchcpp_oladv_json_20261102_e42d38.json](./scratchcpp_oladv_json_20261102_e42d38.json) | 6 | 37 | 进阶竞赛技巧 | OI Advanced Graph（8）、OI Advanced String（6）、OI Advanced Math（6）、OI Advanced DP（6）、OI Advanced DS（5）、OI Advanced Misc（6） |
| [scratchcpp_arduino_json_20261101.json](./scratchcpp_arduino_json_20261101.json) | 3 | 75 | Arduino C++ | Arduino C++（18）、Arduino Setup（19）、Arduino Loop（38）；子分组含 `pin` / `serial` / `bus` / `io` / `analog` / `eeprom` / `time` / `interrupt` / `math` / `string` / `global` / `servo` 等 |

说明：Arduino 扩展为早期数据，其中 18 个积木仍使用历史 `mode: "lc"`（编辑器读入时按 `exp` 处理）；其余扩展未配置 `desc` 悬停说明。

<a id="sec-python"></a>
### 3.3 ScratchPython

Python 积木包含一套核心积木和四套扩展积木。分类按内容使用 `none` 或自定义子分组；核心与部分扩展保留了空的 `py` 子分组（历史兼容），LLM 算法等扩展则直接使用业务子分组，部分分类未显式写 `none`（导入时由编辑器补齐）。

#### 核心积木

| 文件 | 分类数 | 积木数 | 分类构成（积木数） |
|---|---:|---:|---|
| [scratchpython_blocks_i18n.json](./scratchpython_blocks_i18n.json) | 10 | 147 | Import / 导入（7）、Functions / 函数（17）、Classes / 类（7）、Basic / Comments / 基础 / 注释（8）、Variables / 变量（11）、Containers / 容器（18）、Operator / 运算符（30）、Strings / 字符串（14）、Control Flow / 控制流（15）、I/O / Files / 文件（20） |

子分组约定：Functions 含 `argv`；Containers 含 `list` / `dict` / `settuple` / `util`；Operator 含 `math` / `random`；I/O / Files 含 `stdio`。每个积木带 `desc` / `desc_i18n.zh`。

#### 扩展积木

| 文件 | 分类数 | 积木数 | 定位 | 分类构成（积木数） |
|---|---:|---:|---|---|
| [scratchpython_aiapp_json_20261109_18a123.json](./scratchpython_aiapp_json_20261109_18a123.json) | 13 | 112 | AI 应用开发 | AI / Client / 客户端（6）、AI / Prompt / 提示词（9）、AI / Chat / 对话调用（15）、AI / Tools / 工具调用（11）、AI / Structured Output / 结构化输出（6）、AI / Embedding / 向量嵌入（8）、AI / RAG / 检索增强（10）、AI / Utils / 辅助（10）、AI / Image / 图像（6）、AI / Speech / 语音（6）、AI / Multimodal / 多模态（6）、AI / Agent / 智能体（12）、AI / Eval / 评估（7） |
| [scratchpython_llm_json_20261109_e78e12.json](./scratchpython_llm_json_20261109_e78e12.json) | 14 | 146 | LLM 应用开发 | LLM / Tokenizer / 分词器（12）、LLM / Data / 数据准备（16）、LLM / Local Model / 本地模型（16）、LLM / Inference / 推理服务（8）、LLM / Training / 训练（14）、LLM / Alignment / 对齐（8）、LLM / Prompt Engineering / 提示工程（9）、LLM / Evaluation / 评测（10）、LLM / Framework / 应用框架（10）、LLM / Vector Store / 向量库（9）、LLM / Deploy / 部署（9）、LLM / Cache / 缓存限流（9）、LLM / Safety / 安全护栏（6）、LLM / Observability / 可观测（10） |
| [scratchpython_llmalg_json_20261110_c145cf.json](./scratchpython_llmalg_json_20261110_c145cf.json) | 20 | 236 | LLM 算法与实现 | LLM / ALG / Data / 数据（12）、Tokenize / 分词（13）、Embedding / 嵌入（11）、Init / 初始化（10）、Attention / 注意力（12）、Context / 长上下文（11）、Layer / 网络层（13）、Architecture / 结构（10）、Forward / 前向与损失（11）、Objective / 训练目标（12）、Pool / 池化（15）、Decode / 解码（11）、Optim / 优化（11）、Schedule / 调度（10）、Reg / 正则化（11）、Align / 对齐（13）、Quant / 量化（10）、Analysis / 分析（13）、Experiment / 实验（14）、Example / 示例（13） |
| [scratchpython_pytorch_json_20261201.json](./scratchpython_pytorch_json_20261201.json) | 8 | 168 | PyTorch 深度学习 | PyTorch Import / 导入（8）、PyTorch Tensor / 张量（38）、PyTorch Autograd / 自动求导（9）、PyTorch NN / 神经网络（26）、PyTorch Data / 数据（12）、PyTorch Train / 训练（29）、PyTorch Utils / 工具（14）、PyTorch Demo / 示例（32） |

说明：PyTorch 扩展每个积木带 `desc` / `desc_i18n.zh`；AI 应用、LLM 应用、LLM 算法三个扩展未配置悬停说明。LLM 算法中「Example / 示例」下的 13 个积木使用 `model / min-gpt`、`train / lora` 等自定义子分组名。

<a id="sec-javascript"></a>
### 3.4 ScratchJavaScript

| 文件 | 分类数 | 积木数 | 分类构成（积木数） |
|---|---:|---:|---|
| [scratchjavascript_blocks_i18n.json](./scratchjavascript_blocks_i18n.json) | 11 | 206 | Modules / 模块（13）、Functions / 函数（14）、Classes / 类（12）、Basic / Comments / 基础 / 注释（7）、Variables / 变量（22）、Arrays / Objects / 数组 / 对象（44）、Operators / 运算符（27）、Strings / 字符串（22）、Control Flow / 控制流（15）、Async / 异步（17）、Console / I/O / 控制台 / 输入输出（13） |

- 每个积木带 `desc` / `desc_i18n.zh`，分类带 `category_i18n.zh`。
- 子分组使用 `none` 以及自定义的 `array` / `object` / `json`（集中在 Arrays / Objects 分类）。
- 分类顺序参考 Python / C++ / Shell 的核心积木组织方式。

<a id="sec-shell"></a>
### 3.5 ScratchShell

| 文件 | 分类数 | 积木数 | 分类构成（积木数） |
|---|---:|---:|---|
| [scratchshell_blocks_i18n.json](./scratchshell_blocks_i18n.json) | 11 | 314 | Header / 脚本头（17）、Args / 参数（23）、Variables / 变量（10）、Env / 环境变量（27）、Arrays / 数组 / 列表（23）、Operators / 运算符 / 测试（89）、Substitution / 替换 / 展开（27）、Control / 控制（16）、Function / 函数 / 别名（5）、I/O / 输入输出（23）、Commands / 常用命令（54） |

- 分类带 `category_i18n.zh` 中文名，目前未配置 `desc` 悬停说明。
- 同时覆盖 Bash / sh 与 csh 风格：子分组按 `sh-*`、`csh-*` 前缀区分，另有 `file` / `text` / `system` / `task` / `archive` / `net` 等常用命令子分组。

<a id="sec-archive"></a>
## 4. 归档、重复与辅助文件

以下文件不计入第 2 节统计：

| 文件 | 说明 |
|---|---|
| [scratchjavascript_blocks_i18n_1797568737325.json](./scratchjavascript_blocks_i18n_1797568737325.json) | 核心 JavaScript 积木的时间戳副本，11 类 / 206 个，积木内容与主文件一致，仅部分分类的 `collapsed` 状态不同 |
| [scratchpython_blocks_i18n_20261101.json](./scratchpython_blocks_i18n_20261101.json) | 旧版核心 Python 积木，9 类 / 88 个 |
| [pinyin_blocks.json](./pinyin_blocks.json) | 拼音输入法辅助数据，28 类 / 491 个子分组 / 8269 条记录（标点、单字、词组、整句），不属于编辑器积木集；由 [gen_pinyin_blocks.py](./gen_pinyin_blocks.py) 生成 |
| [scratchpython_aiapp_json_20261109_18a123.md](./scratchpython_aiapp_json_20261109_18a123.md)、[scratchpython_llm_json_20261109_e78e12.md](./scratchpython_llm_json_20261109_e78e12.md)、[scratchpython_llmalg_json_20261110_c145cf.md](./scratchpython_llmalg_json_20261110_c145cf.md) | Python 扩展配套说明文档 |
| [scratchpython_pytorch_json_20261201.md](./scratchpython_pytorch_json_20261201.md)、[scratchpython_pytorch_json_20261202.md](./scratchpython_pytorch_json_20261202.md) | PyTorch 扩展配套说明文档（两个版本） |
| [scratchpython_tensorflow_json_20261202.md](./scratchpython_tensorflow_json_20261202.md) | TensorFlow 积木说明文档；目前只有说明，尚无对应 JSON 积木集 |
| [scratchcpp_block_json_ai_prompt.txt](./scratchcpp_block_json_ai_prompt.txt)、[scratchpython_block_json_ai_prompt.txt](./scratchpython_block_json_ai_prompt.txt)、[scratchverilog_block_json_ai_prompt.txt](./scratchverilog_block_json_ai_prompt.txt)、[scratchjavascript_block_json_ai_prompt.txt](./scratchjavascript_block_json_ai_prompt.txt) | AI 生成积木的提示词模板，见 [第 6 节](#sec-ai) |

<a id="sec-schema"></a>
## 5. 积木 JSON 格式说明

> 本节描述新生成数据应遵循的规范；第 3 节中部分历史扩展 JSON 生成较早，可能缺少 `desc`、`category_i18n` 或仍使用 `lc` 模式，编辑器对旧数据做了兼容处理（见 [5.9](#sec-schema-compat)）。

<a id="sec-schema-top"></a>
### 5.1 顶层结构

顶层必须是一个**非空数组**，每个元素是一个分类对象：

```json
[
  {
    "id": "cat-js-var",
    "category": "Variables",
    "category_i18n": { "zh": "变量" },
    "icon": "database",
    "collapsed": false,
    "subgroups": {
      "none": [],
      "array": []
    }
  }
]
```

<a id="sec-schema-category"></a>
### 5.2 分类对象

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `id` | string | 是 | 分类唯一标识，建议 `cat-<语言>-<短名>`，如 `cat-js-var`；全局唯一 |
| `category` | string | 是 | 分类显示名，如 `"Variables"` 或 `"变量"`；增量导入按此字段匹配分类 |
| `category_i18n` | object | 否（新数据建议提供） | 中文分类名，当前约定只含 `zh` 键：`{ "zh": "变量" }` |
| `icon` | string | 是 | 图标名，不带 `fa-` 前缀，必须在编辑器图标白名单内 |
| `collapsed` | boolean | 是 | 面板中是否默认折叠，只能是 `true` / `false` |
| `subgroups` | object | 是 | 子分组映射：键为子分组名，值为积木数组；新生成数据必须包含 `none` 键（可为空数组）；历史数据可省略空键，导入时补齐 |

<a id="sec-schema-subgroups"></a>
### 5.3 子分组 subgroups

`subgroups` 是对象而不是数组：

```json
"subgroups": {
  "none": [ 积木对象... ],
  "自定义子分组名": [ 积木对象... ]
}
```

- 新生成数据中 `none` 必须存在（可为空数组）；渲染时 `none` 不显示分组标签。
- 其余子分组的键名显示为分组标签，渲染顺序按对象键的插入顺序；空数组不显示标签。
- 历史 JSON 中部分分类省略了内容为空的子分组键（例如 Verilog 核心、Python 核心/扩展），编辑器导入时会自动补齐 `none` 等约定键；但按提示词新生成的数据应显式写全。
- 各语言约定（新生成数据应写全这些键）：

| 语言 | 约定键 | 说明 |
|---|---|---|
| Verilog | `none`、`v`、`va` | `none` 通用；`v` 仅数字 Verilog；`va` 仅 Verilog-AMS 模拟域 |
| C++ | `none`、`c`、`cpp` | `none` 通用；`c` 显示为 C；`cpp` 显示为 C++；GTK 扩展另用 `gtk2` / `gtk3` / `gtk4`，Arduino 扩展用 `pin` / `serial` / `bus` 等自定义键 |
| Python | `none`、`py` | `py` 保留为空数组（历史兼容）；核心分类另用 `argv`、`list`、`dict`、`settuple`、`util`、`math`、`random`、`stdio`，扩展可自定义子分组 |
| JavaScript | `none` | 可追加任意自定义键，常用 `array` / `object` / `json`；不需要 `c` / `cpp` |
| Shell | `none` | 常用 `sh-*` / `csh-*` 及 `file` / `text` / `system` / `task` / `archive` / `net` 等自定义键 |

<a id="sec-schema-block"></a>
### 5.4 积木对象

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `id` | string | 是 | 积木唯一标识，全局唯一；建议按语言加前缀：`v-` / `va-`、`c-` / `cpp-`、`py-`、`js-`、`sh-` |
| `icon` | string | 是 | 图标名，不带 `fa-` 前缀，必须在白名单内 |
| `label` | string | 是 | 积木面板显示文字；通常为代码首行或 `head ... tail` 缩写；增量导入按 `label` 匹配积木，同一分类内避免重复 |
| `code` | string | 是 | 实际插入编辑器的代码片段；多行用 `\n` 表示，缩进按语言约定 |
| `mode` | string | 是 | 插入模式，只能是 `"line"` 或 `"exp"`；历史值 `"lc"` 视同 `"exp"` |
| `desc` | string | 新数据必填 | 英文功能说明，单行，悬停时显示；历史数据可缺省 |
| `desc_i18n` | object | 新数据必填 | 中文功能说明，当前约定只含 `zh` 键：`{ "zh": "..." }`；显示时优先当前界面语言，缺失则回退 `desc` |

`desc` / `desc_i18n.zh` 写法要求：

- 讲清「这个积木做什么 / 插入后得到什么效果」，不要只复述 `label` 或 `code`，也不要写「这是一个积木」这类空话。
- 英文与中文语义一致，每条一句话、单行（不含换行），建议英文 15–120 字符、中文 10–60 字，最长不超过 160 字符。
- 说明中尽量不用双引号；必须使用时按 JSON 规则转义。

<a id="sec-schema-mode"></a>
### 5.5 mode 插入模式

| 值 | 名称 | 插入行为 | 适用场景 |
|---|---|---|---|
| `line` | 行插入 | 插入到当前行行首，保留缩进；多行模板首行不加缩进，后续行加当前缩进（空行不加），末尾补换行与缩进 | 声明、赋值、函数/类、模块、`if` / `for` / `while`、块结构等完整语句 |
| `exp` | 表达式插入 | 插入到光标/鼠标所在的确切字符位置；单行且开启「表达式去分号」时自动去掉末尾 `;`，多行不去分号但后续行加当前缩进 | 运算符、函数调用、表达式片段、可嵌入其他语句的片段 |

历史兼容：旧版 `lc` 在导入或读取时统一升级为 `exp`。

<a id="sec-schema-icon"></a>
### 5.6 图标 icon

- `icon` 填编辑器内置图标名，**不带 `fa-` 前缀**（例如 `code`、`file-import`、`list`、`terminal`、`database`、`bolt`、`cube`）。
- 分类和积木都必须填；优先使用对应语言提示词文件中的图标白名单，不要编造新图标名。
- 各语言白名单略有差异，生成时以该语言提示词文件为准。

<a id="sec-schema-conventions"></a>
### 5.7 字符串、缩进与各语言差异

所有 JSON 文件必须严格合法：双引号字符串、无注释、无尾随逗号；字符串中的双引号写 `\"`，反斜杠写 `\\`，换行写 `\n`（两个字符，不是真实换行），制表符写 `\t`；`code` 中不要使用制表符。

| 语言 | 缩进约定 | 特殊约定 |
|---|---|---|
| Verilog | 3 个空格一级 | 多行块内部的占位空行用「缩进空格 + 换行」表示；不要在 `code` 末尾留多余空行；不要使用任何占位符（如 `{{STD}}`） |
| C++ | 4 个空格一级 | 当前 JSON 直接写 `std::`（历史 `{{STD}}` 占位符已在内置数据中展开）；`c` 子分组通常不用 `std::`，`cpp` 子分组的 `cout` / `cin` / `string` / 数学函数等使用 |
| Python | 4 个空格一级 | 不加结尾分号；`if` / `for` / `while` / `def` / `class` / `try` / `with` 等多行结构用 `line`，`code` 末尾写 `\n    ` 让光标落在缩进后的空行 |
| JavaScript | 4 个空格一级 | 直接写原生 JavaScript；模块可用 ES Module（`import` / `export`）或 CommonJS（`require` / `module.exports`） |
| Shell | 4 个空格一级 | 直接写 Bash / sh 或 csh 语法；按 `sh-*` / `csh-*` 子分组区分风格 |

<a id="sec-schema-example"></a>
### 5.8 最小示例

```json
[
  {
    "id": "cat-js-var",
    "category": "Variables",
    "category_i18n": { "zh": "变量" },
    "icon": "database",
    "collapsed": false,
    "subgroups": {
      "none": [
        {
          "id": "js-let-num",
          "icon": "database",
          "label": "let x = 10;",
          "code": "let x = 10;",
          "mode": "line",
          "desc": "Declare a block-scoped variable x initialized to 10.",
          "desc_i18n": { "zh": "声明块级作用域变量 x，初始值为 10。" }
        }
      ],
      "array": []
    }
  }
]
```

<a id="sec-schema-compat"></a>
### 5.9 兼容性与校验

- 编辑器导入时会做结构归一化：补齐缺失的 `none` / `v` / `va` 等约定键、迁移历史 `c` / `cpp` 结构、补齐缺失的 `id` 与图标，并把 `lc` 模式转为 `exp`。但**新生成的数据应显式写全约定键和字段**，不要依赖导入时的兜底。
- 所有 `id`（分类与积木）应全局唯一；同一分类内 `label` 不要重复，否则增量导入会互相覆盖。
- 增量导入规则：按分类 `category` 和积木 `label` 合并；已存在的积木替换，不存在的积木追加到对应子分组末尾。
- 覆盖导入规则：清空现有积木，完全使用导入的配置。
- 建议每次生成后用 `python -m json.tool <file>` 或任意 JSON 校验器检查语法，再按 [6.4 检查清单](#sec-ai-checklist) 核对结构。

<a id="sec-ai"></a>
## 6. 使用 AI 生成积木

<a id="sec-ai-flow"></a>
### 6.1 生成流程

1. **明确需求**：确定目标语言、主题/分类、每类积木数量、必须覆盖的知识点、依赖库与初始化代码、子分组方式，以及是否需要中英文悬停说明。
2. **选择提示词**：从 [6.2 提示词文件](#sec-ai-prompts) 选择对应语言的提示词，把完整提示词和需求一起发给 AI。
3. **小批量生成**：先让 AI 生成 1 个分类（建议 8–15 个积木）验证格式和代码质量，确认后再扩展到更多分类。
4. **保存与校验**：把输出保存为 JSON 文件，检查 JSON 语法、字段、唯一 `id`、`mode`、图标、缩进和代码可运行性（见 [6.4](#sec-ai-checklist)）。
5. **导入编辑器测试**：在编辑器中通过「导入积木配置」载入，实际点击插入，检查缩进、换行、光标位置、`line` / `exp` 行为和悬停说明。
6. **入库与同步文档**：将通过测试的 JSON 放入 `blocks/`，更新 [第 2、3 节](#sec-overview) 的统计和分类说明，重新生成 [blocks.html](./blocks.html)。

<a id="sec-ai-prompts"></a>
### 6.2 提示词文件

| 语言 | 提示词文件 | 期望输出 | 关键约束 |
|---|---|---|---|
| Verilog | [scratchverilog_block_json_ai_prompt.txt](./scratchverilog_block_json_ai_prompt.txt) | 纯 JSON 数组（不要 Markdown 围栏和解释） | `subgroups` 必须含 `none` / `v` / `va`；3 空格缩进；禁止占位符和 `\t` |
| C++ | [scratchcpp_block_json_ai_prompt.txt](./scratchcpp_block_json_ai_prompt.txt) | 纯 JSON 数组 | `subgroups` 必须含 `none` / `c` / `cpp`；4 空格缩进；直接写 `std::` |
| Python | [scratchpython_block_json_ai_prompt.txt](./scratchpython_block_json_ai_prompt.txt) | JavaScript 数组字面量 `const DEFAULT_BLOCKS_PYTHON = [...]`（注意不是纯 JSON） | `subgroups` 必须含 `none` / `py`；4 空格缩进；不加分号；Containers 有固定子分组规则 |
| JavaScript | [scratchjavascript_block_json_ai_prompt.txt](./scratchjavascript_block_json_ai_prompt.txt) | 纯 JSON 数组 | `subgroups` 必须含 `none`；可自定义 `array` / `object` / `json`；4 空格缩进 |
| Shell | 暂无专用提示词 | 建议复用 JavaScript 提示词的结构，改为 Shell 语法与子分组约定 | `subgroups` 必须含 `none`；可用 `sh-*` / `csh-*` 等自定义键；4 空格缩进 |

使用提示词时的注意事项：

- 提示词文件中的规则是生成约束，**第 5 节的字段说明是通用格式基准**；如果两者细节有出入（例如历史占位符说明），以第 5 节和实际编辑器行为为准，并在生成前向 AI 说明清楚。
- Python 提示词要求输出的是 JavaScript 数组字面量，方便直接粘贴进 `index.html` 的 `DEFAULT_BLOCKS_PYTHON`；如需保存为 `.json` 文件，可要求 AI 改输出标准 JSON（双引号、无变量声明）。
- 提示词里的图标白名单是硬约束；如模型编造图标名，要求其从白名单中选语义最接近的替换。

<a id="sec-ai-template"></a>
### 6.3 需求描述模板

把下面的模板填好后，连同对应语言的提示词文件一起发给 AI：

```text
请为【语言】生成一份积木配置，严格遵循我提供的提示词文件中的格式与约束。

目标：
- 主题 / 新分类名：【例如：网络请求 / HTTP Client】
- 分类数：【N】；每个分类积木数：【范围或固定值】
- 必须覆盖的功能点：【...】
- 依赖库与初始化要求：【...】
- 子分组方式：【例如 none + 自定义子分组名】
- 语言版本 / 运行环境：【例如 Python 3.10 + requests】
- 是否需要中英文悬停说明：需要（desc 英文 + desc_i18n.zh 中文，均非空单行）

输出要求：
- 只输出合法的 JSON（或按提示词要求输出数组字面量），不要解释、不要多余文字。
- 所有 id 全局唯一；所有 label 不重复；所有 icon 必须在白名单内。
- 多行 code 用 \n 分隔，按该语言约定缩进，不使用制表符。
- 输出前请按提示词中的自检清单逐条核对。
```

<a id="sec-ai-checklist"></a>
### 6.4 生成后检查清单

- [ ] 文件能被 JSON 解析（或数组字面量语法正确，无尾逗号、无注释、无真实换行代替 `\n`）。
- [ ] 顶层是非空数组；每个分类有 `id`、`category`、`icon`、`collapsed`、`subgroups`。
- [ ] `subgroups` 含 `none` 及该语言要求的固定键（如 `v` / `va`、`c` / `cpp`、`py`）。
- [ ] 所有分类和积木的 `id` 全局唯一；同一分类内 `label` 不重复。
- [ ] 每个积木有 `id`、`icon`、`label`、`code`、`mode`、`desc`、`desc_i18n`；`desc_i18n` 只含 `zh` 键。
- [ ] `mode` 只出现 `line` / `exp`（不出现 `lc` 等旧值）。
- [ ] `icon` 全部在对应语言的图标白名单内，不带 `fa-` 前缀。
- [ ] `code` 是合法、可运行的语言片段；缩进符合约定，无制表符、无占位符、无多余尾随空行。
- [ ] `desc` 与 `desc_i18n.zh` 均非空、单行、语义一致，且不是简单复述 `label` / `code`。
- [ ] 实际导入编辑器测试：面板显示正常，点击/拖拽插入位置与缩进正确，悬停说明能显示。

<a id="sec-ai-import"></a>
### 6.5 导入编辑器与入库

- **导入**：编辑器积木面板菜单 →「导入积木配置」→ 选择 JSON 文件 → 选择「覆盖导入」或「增量导入」。
  - 覆盖导入：清空现有积木，完全使用导入的配置。
  - 增量导入：按分类 `category` 和积木 `label` 合并；已存在替换，不存在追加到对应子分组末尾。
- **导出**：积木面板菜单 →「导出积木配置」，生成 `blocks-config-<时间戳>.json`，可另存到本目录作为新积木集。
- **存储**：编辑器把当前积木配置保存在 localStorage 的 `blocks-config-v2` 键中。
- **内置核心积木**：五种语言的核心积木内置在 `index.html` 的 `DEFAULT_BLOCKS_*` 常量中；`blocks/` 下的 JSON 用于归档、导入、AI 生成参考和二次开发。修改核心内置积木需要改母板 `index.html` 并运行 `python build.pyx` 重建派生页面。
- **入库**：新增或更新 JSON 后，同步更新本文件第 2、3 节统计，并重新生成 `blocks.html`（页面数据为内嵌静态数据，不会自动读取新 JSON）。

<a id="sec-maintenance"></a>
## 7. 维护说明

- **数据源**：以 `blocks/*.json` 的实际内容为准；本文件中的统计数字和 `blocks.html` 都是基于这些 JSON 的汇总。
- **本文件的 HTML 版**：修改本文件后，在项目根目录运行 `md2html.bat`（或 `python md2html.pyx`）重新生成 [README_blocks.html](./README_blocks.html)。脚本无第三方依赖，同时保留 `md2html.py` 与 `md2html.pyx` 两份相同副本（`.pyx` 为主用版本，避免 `.py` 被环境加密）；也支持把任意 `.md` 文件拖到 `md2html.bat` 上或传入路径批量转换。
- **配套 Markdown**：`scratchpython_*.md` 等说明文档的汇总数字可能滞后于 JSON，如有冲突以 JSON 为准。
- **新增积木集时**：
  1. 把校验通过的 JSON 放入 `blocks/`，文件名建议 `scratch<语言>_<主题>_json_<YYYYMMDD>.json`。
  2. 更新本文件第 2 节总览和第 3 节对应语言的分类构成。
  3. 重新生成 `blocks.html`，确保页面数据、统计与 README 一致。
  4. 如新增了语言或新的 AI 生成规范，补充对应提示词文件和 [6.2 节](#sec-ai-prompts)。
- **校验建议**：提交前检查所有相对链接是否存在、JSON 是否可解析、`id` 是否唯一，以及 `blocks.html` 中的数量是否与 JSON 一致。
