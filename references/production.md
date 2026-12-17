# 绘图与发布

## 从空目录创建

使用 Python 3.10+，依赖 markdown-it-py、matplotlib 和 Pillow 10.1+。缺少时在独立环境安装。以下为 PowerShell 示例，路径可换成其他技能根目录与项目目录。

```powershell
$skill = Join-Path $HOME '.codex/skills/inference-deep-dive'
$project = Join-Path (Get-Location) 'inference_article'
New-Item -ItemType Directory -Path $project -ErrorAction Stop
Copy-Item "$skill/assets/article.md","$skill/assets/draw.py" -Destination $project
python "$project/draw.py"
python "$skill/scripts/publish.py" $project
```

上面命令生成可预览的例稿。正式交付前替换样稿和示例绘图调用，重新运行最后两行。已有项目只增补，切勿把样例覆盖到现有稿件。增补时读取当前最大图号和绘图脚本，必要时把图形函数与样例调用分开。示例脚本执行时会重写 01、02，新增图片要先更换图号。中间插图先规划旧号到新号的对应关系，从备份重新编号，保留用户原图。

## 画图准则

模板使用白底、Times New Roman 或 STIX、深蓝文字、灰蓝细线与虚线分栏。蓝色代表输入、紫色代表缓存、橙色代表额外开销、青绿代表保留或优化。用英文短标签和中文图注。图上沿用斜体写测试条件，中间用 (a)(b) 对照，底部写单位、假设或适用范围。参考风格不代表通过 NeurIPS 投稿格式认证。

- 机制图用 start、box、cells、line、down、txt 组装。方格应表现本地行、分片、缓存命中或时间段等实际差异。时序示意不要假装按耗时比例绘制。
- 实验图用 Matplotlib，数据保留在脚本或项目根 CSV。纵轴写单位和方向，标出基线。估算用空心点，实测用实心点。三种不同计量范围分面展示。不要从不清晰的图片捏造精确数值。
- save(n) 输出 figures/NN.png、.svg、.pdf。讲解原图时核对出处、许可和图号，将可用原图保存为 originals/NN.png 并内嵌到正文，保留署名、水印、图例和坐标。交互图保留原始渲染截图，注明静态截图。没有可用原图时说明限制，改用明确标注的自绘解释，不能只留链接。插入补图可用 ![图 26a](originals/26a.png) 和对应的 *图 26a｜日期 · 机构 · 原文图号及说明*，无需改动后续主图编号。检查 HTML 离线显示和压缩包原图，不给原图伪造矢量版本。
- 每幅图用独立段落，图注与图之间空一行，参照下例。作者原创示意需标明假设，基于资料重绘需写日期和来源。实际数据结论在附近给出可点击原文链接。

```markdown
![图 1](figures/01.png)

*图 1｜12 月 16 日 · AMD 与 vLLM。根据原文图 4 重绘，时间轴仅示意执行顺序。*
```

## 来源标签

沿用 assets/article.md 的三行条目和两个空格硬换行。来源列表之后空一行，以 **阅读路线**、**沿请求路径排查**、分隔线或下一个一级标题结束。旧稿重发前先逐条核实并补标签。发布器检查四项齐全与 PR 状态，HTML 内联样式在窄屏自动换行。发布前对照原始实验人工复核标签含义。

## 发布器约定

在项目目录运行 python publish.py 可从素材包再生成；从技能目录运行时显式传项目路径。用 --zip-name 指定同级压缩包名，例如 Kimi31-Combined.zip。发布器读取可信的 UTF-8 article.md，支持表格、数学公式、内联样式与本地 PNG。公式用反斜线方括号包围，行内表达式用反斜线圆括号。段落字号 17px、行高 1.88，正文宽度上限 790px。压缩包收录 article.md、wechat.html、preview.jpg、引用的同名图件、publish.py、根目录 draw*.py 和 CSV，以及 sources 里的源码、索引与数据。

逐项核对手机可读性、标题数、图注和实际图号、数值单位、可点击的来源、日期标签、图例遮挡和图表基线。查看 preview.jpg 后放大密集图。HTML 离线可读，公众号编辑器若过滤内嵌图，使用包内同号 PNG。压缩包不应包含无关文件。
