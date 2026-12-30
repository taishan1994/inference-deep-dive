# Inference Deep Dive

[![Inference Deep Dive 在线展示页](https://taishan1994.github.io/inference-deep-dive/cover.png)](https://taishan1994.github.io/inference-deep-dive/)

**[进入在线展示页 →](https://taishan1994.github.io/inference-deep-dive/)**　按模型浏览推理优化文章，或搜索瓶颈标题直达对应章节。

面向大模型推理工程师的 Codex Skill。它把技术报告、部署复盘、源码和性能实验整理成中文技术文章，围绕三个问题展开。**时间花在哪里？改动省掉了哪些工作？换一套硬件或负载，收益还成立吗？**

例如，长会话的前缀缓存已经命中，解码第一步却仍然很慢。这个 Skill 会沿着预填充、缓存交接和解码的执行顺序，检查首步需要的历史块是否已经就绪，区分预热、读取和同步各自的开销，再对照不同引擎的做法。

## 快速安装

需要 Git、Codex 和 Python 3.10 或更高版本。克隆到 Codex 的用户技能目录。若已有同名技能，请先备份本地积累的 `references/sources.md`。

**Windows PowerShell**

```powershell
$skill = Join-Path $HOME ".codex/skills/inference-deep-dive"
git clone https://github.com/taishan1994/inference-deep-dive.git $skill
python -m pip install -r "$skill/requirements.txt"
```

**macOS / Linux**

```bash
skill="$HOME/.codex/skills/inference-deep-dive"
git clone https://github.com/taishan1994/inference-deep-dive.git "$skill"
python3 -m pip install -r "$skill/requirements.txt"
```

在 Codex 中开启新会话，输入 `$inference-deep-dive`。检索外部资料需要联网和相应的搜索工具。绘图、排版和来源管理可以在本地运行。

## 怎么用

### 调研一个模型

```text
$inference-deep-dive 调研 MiniMax-M4 的推理部署优化，重点分析长上下文
首步解码和稀疏 KV 读取。区分官方实验、社区 PR 和其他模型上的验证，
生成完整的中文图文和离线素材包。
```

### 增补已有文章

```text
$inference-deep-dive 更新 ./minimax_m4/article.md。
追踪 vLLM 和 SGLang 的相关 PR，核对合并状态、测试硬件和回退条件。
把新证据并入原有瓶颈章节，保留现有图号。
```

### 只做技术调研

```text
$inference-deep-dive 对比两种 KV 卸载方案。重点解释哪些读取能与计算重叠，
哪些仍会阻塞注意力。只给结论、实验条件和原始资料链接，不生成文章。
```

## 核心功能

| 功能 | 具体做法 |
|---|---|
| 系统检索 | 从模型版本追到技术机制，再查代码实现、独立验证和负收益案例。覆盖官方、vLLM、SGLang、其他引擎、硬件算子、缓存通信、服务评测、论文和反例九项渠道。 |
| 瓶颈分析 | 按请求路径识别受限资源，解释哪些计算、访存和等待可以减少、合并或重叠。将跑分放回对应的技术问题下。 |
| 来源标签 | 在开头逐条标明资料类型、验证范围、机器配置和部署框架。区分生产流量、基准回放、模拟接受率、组件测试和待验证提案。 |
| 技术配图 | 用 Matplotlib 制作论文风格的机制图、时序图和对照图。讲解原文图片时内嵌可使用的原图，交互图注明静态截图。 |
| 增量维护 | 按模型与规范化 URL 维护来源。允许同一论文关联多个模型，更新条目时保留历史版本。 |
| 离线交付 | 从 Markdown 生成内嵌图片的 HTML、整套配图预览和 ZIP 素材包。|
| 完稿同步 | [维护者发布流程](references/gallery.md)可同时更新 examples 和 GitHub Pages。普通安装默认只生成本地文件。 |

内置[来源索引](references/sources.md)收录 Kimi K3.1 Pro、DeepSeek-V4.1-Flash 和 MiniMax-M4 等案例。使用旧记录时需重新核对版本和实验条件。

## 模型瓶颈分析

每个模型一篇离线 HTML，论文、工程实现和实验条件放在对应的瓶颈章节。性能数据来自原作者，使用前请核对权重版本与许可。

| 模型 | 瓶颈数 | 推理主题 |
|---|---:|---|
| [DeepSeek-V4.1-Flash](examples/deepseek-v4.1-flash.html) | 9 | 索引、Engram 预取与 1214 版草稿调度 |
| [Kimi K3.1 Pro](examples/kimi-k3.1-pro.html) | 21 | 混合缓存、跨机交接与草稿验证 |
| [MiniMax-M4](examples/minimax-m4.html) | 10 | 技术报告案例，稀疏选块与分层存储（公开权重未核实） |
| [Qwen4-35B-A3B](examples/qwen4-35b-a3b.html) | 5 | 显存分配、冷专家卸载与投机验证 |
| [GLM-5.4](examples/glm-5.4.html) | 4 | 循环层复用、解码页共享与草稿步数 |
| [Hy4.1-flash](examples/hy4.1-flash.html) | 4 | 草稿复用、驱逐后恢复与请求排队 |
| [ERNIE-5.5-Flash-Preview](examples/ernie-5.5-flash-preview.html) | 3 | 稀疏索引、专家带宽与路由融合 |
| [MiMo-V2.6-Pro-MOPD](examples/mimo-v2.6-pro-mopd.html) | 3 | 长会话缓存、草稿验证与工具重复调用 |
| [Ling-3.3-flash](examples/ling-3.3-flash.html) | 3 | 混合缓存恢复、并行草稿与压缩历史 |
| [Step-5-Preview](examples/step-5-preview.html) | 3 | 专家分发、缓存精度与稀疏读块 |

## 输出示例

以下流程使用仓库内的[两节示范稿](assets/article.md)，可在不调用模型的情况下验证绘图与发布。在仓库根目录执行，示例目录需尚未创建。

```powershell
New-Item -ItemType Directory -Path demo -ErrorAction Stop
Copy-Item assets/article.md,assets/draw.py -Destination demo
python demo/draw.py
python scripts/publish.py demo
```

| 产物 | 用途 |
|---|---|
| `demo/article.md` | 可继续编辑的文章源稿 |
| `demo/wechat.html` | 可独立离线阅读的 HTML，沿用既有文件名 |
| `demo/figures/` | 自绘 PNG、SVG 和 PDF |
| `demo/preview.jpg` | 全部配图的缩略预览 |
| `demo.zip` | 正文、图片、脚本和发布文件 |

![示范稿的两张技术配图](docs/preview.jpg)

完整调研还会在项目中维护 `sources.csv` 和 `search_log.csv`。使用原图时，文件单独保存在 `originals/`。

## 脚本与验证

在仓库根目录运行以下命令，将 `project` 替换为文章目录。

```bash
# 检查最近一轮检索记录，定向追问可追加 --focused
python scripts/check_search.py project/search_log.csv

# 预览并写回已核实来源
python scripts/update_sources.py project/sources.csv --dry-run
python scripts/update_sources.py project/sources.csv

# 检查标题、来源标签和图号，然后生成离线稿件
python scripts/publish.py project

# 在临时目录中执行来源管理回归测试
python tests/test_update_sources.py
```

- 检索记录从 [search_log.csv](templates/search_log.csv) 复制。每轮使用唯一的 `round_id`，同一轮的记录共同使用该编号。
- 来源清单使用 UTF-8，列为 `model,date,title,url,note`。回写会修改本地技能目录里的索引，不会自动提交 Git。更新技能前请先保存本地改动。
- 脚本检查记录和格式。来源真实性、PR 最新状态、性能归因和图片使用条件仍需逐项核实。发布器只用于可信的 Markdown 输入。

## 仓库导航

- [SKILL.md](SKILL.md) — Codex 调用规则与文章结构
- [系统检索流程](references/research-protocol.md) — 检索范围、证据核对和标签规范
- [绘图与发布说明](references/production.md) — 图形样式、图片编号与发布约定
- [配图源码](assets/draw.py) — 可复用的绘图函数和示例
- [来源管理测试](tests/test_update_sources.py) — 多模型去重、修订历史与异常输入
