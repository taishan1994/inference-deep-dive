# 检索路线

以完整模型名、仓库名和代际别名分别搜索。先查英文技术博客、团队文档、模型卡、论文与开源 release，再查中文部署复盘。由引用链追踪图号、公开的 benchmark 配置、原始数字与代码。搜索结果摘要仅用于发现来源。

- 论文从 [arXiv](https://arxiv.org/)、[OpenReview](https://openreview.net/) 入手，查方法、模型表和消融。区分相关工作里提到的模型与真正受测的模型。
- 平台与提交记录从 [InferenceX](https://inferencex.semianalysis.com/)、[NVIDIA Dynamo](https://docs.nvidia.com/dynamo/dev/recipes/kimi-k3-1-pro)、[vLLM](https://vllm.ai/blog)、[SGLang](https://www.sglang.io/blog)、[TensorRT-LLM](https://nvidia.github.io/TensorRT-LLM/) 追到原始配置。模型背景另查 [Kimi 官方技术博客](https://www.kimi.com/en/blog/kimi-k3-1-pro)。这些入口不一定是性能数据出处。
- 服务团队重点找 Verda、Modal、LightSeek、AMD、Inferact、Red Hat、PegaInfer 的文章或代码。检索组合可用模型名配 AgentX、prefill、TTFT、DCP、RDMA、DSpark、checkpoint、rollback、kernel fallback、benchmark、KV cache。跨引擎注意开关语义不同。
- 对照数字先记基线与单位。复核是否为模拟接受率、合成回放、单次运行、官方提交、第三方自测。负面结果和中途回退同样保留。多份资料互引时只把首发实验计一次。

# 推理部署检索源与 Kimi K3.1 Pro 案例索引

原稿为 2026 年的检索快照。下次写作时打开对应页面，复核版本和测量条件。以原始文章为准，不把下列索引日期平移到其他模型。

## 原稿使用的直接来源

### 2026-09-23 · SGLang · Unified Radix Cache

混合模型的安全复用边界。

- [SGLang · Unified Radix Cache](https://www.sglang.io/blog/unified-radix-cache)

### 2026-10-19 · SGLang · HiCache

分层恢复和增量快照。

- [SGLang · HiCache](https://www.sglang.io/blog/hicache)

### 2026-11-03 · LightSeek · TokenSpeed

GB300 上的 KVP、DCP 和回退内核。

- [LightSeek · TokenSpeed](https://lightseek.org/blog/tokenspeed-kimi-k3-1)

### 2026-11-04 · vLLM · Day‑0

DSA、切分查询、缓存布局和 DSpark 预览版。

- [vLLM · Day‑0](https://vllm-project.github.io/2026/11/04/kimi-k31-pro.html)

### 2026-11-04 · SGLang 与 Miles

PP、PCP、MegaKernels、DFlash2 与 AgentX。

- [SGLang 与 Miles](https://www.sglang.io/blog/kimi-k3.1-pro-day0-support)

### 2026-11-04 · AMD · ATOM

MI355X 双内核解码。

- [AMD · ATOM](https://www.amd.com/en/developer/resources/technical-articles/2026/kimi-k3-1-pro-on-amd-instinct-gpus.html)

### 2026-11-06 实测 · PegaInfer · kern-k31

SGLang 解码前向替换，合成多轮测试。

- [PegaInfer · kern-k31](https://github.com/pegainfer-project/kern-k31/blob/main/docs/try-in-sglang.md)

### 2026-11-09 版本发布 · FutureMLS Lab · FlashStates

v0.1.0 版本说明、实现及 Kimi 对照表。

- [FlashStates](https://github.com/FutureMLS-Lab/FlashStates)
- [v0.1.0](https://github.com/FutureMLS-Lab/FlashStates/releases/tag/v0.1.0)
- [what-flashstate-changes.md](https://github.com/FutureMLS-Lab/FlashStates/blob/main/docs/what-flashstate-changes.md)
- [README.md](https://github.com/FutureMLS-Lab/FlashStates/blob/main/benchmarks/README.md)

### 2026-11-24 · LightSeek · TokenSpeed

MI355X 索引、混批与投机。

- [LightSeek · TokenSpeed](https://lightseek.org/blog/tokenspeed-kimi-k3-1-pro-mi355x.html)

### 2026-12-01 · Inferact 与 Red Hat AI

正式版 DSpark 与独立缓存组。

- [Inferact 与 Red Hat AI](https://vllm.ai/blog/2026-12-01-inferact-redhat-speculative-decoding)

### 2026-12-01 发布介绍 · Inferact · DSpark 模型卡

日期指 vLLM 发布文章，模型卡的当前数值需单独核查。

- [Inferact · DSpark 模型卡](https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark)

### 2026-12-03 · Verda

服务单元、路由与分层缓存。

- [Verda](https://verda.com/blog/inside-verda-inference-kimi-k3-1-pro)

### 2026-12-08 · Modal

双 die 访存、能耗与 TMA。

- [Modal](https://modal.com/blog/reprogramming-rubin)

### 2026-12-08 更新 · NVIDIA · Modeling V2

GB300 版本与草稿同时变化的系统对照。

- [NVIDIA · Modeling V2](https://nvidia.github.io/TensorRT-LLM/blogs/tech_blog/blog34_Modeling_V2_Exploring_a_Refactor_of_Modeling_Code_for_the_Agent_Era.html)

### 2026-12-10 · vLLM · Vera Rubin

跨平台吞吐、部署、调度与内核。

- [vLLM · Vera Rubin](https://vllm-project.github.io/2026/12/10/kimi-k31-pro-vera-rubin.html)

### 2026-12-10 · vLLM · 交互图

图 2 显存、图 3 并行、图 4 解码步、图 5 单层耗时。

- [k31r-figure-2.html](https://vllm-project.github.io/assets/interactive_pages/k31r-figure-2.html?v=2)
- [k31r-figure-3.html](https://vllm-project.github.io/assets/interactive_pages/k31r-figure-3.html)
- [k31r-figure-4.html](https://vllm-project.github.io/assets/interactive_pages/k31r-figure-4.html?v=2)
- [k31r-figure-5.html](https://vllm-project.github.io/assets/interactive_pages/k31r-figure-5.html?v=2)

### 2026-12-16 · AMD 与 vLLM

跨机交接、显存预留、SPF、EP 与回滚。

- [AMD 与 vLLM](https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x)

### 2026-12-16 更新 · NVIDIA · TensorRT-LLM 部署指南

草稿滑窗、槽位与传输条件。

- [NVIDIA · TensorRT-LLM 部署指南](https://nvidia.github.io/TensorRT-LLM/latest/deployment-guide/deployment-guide-for-kimi-k3.1-pro-on-trtllm.html)

### 2026-10-09 修订 · DASC

通道衰减与状态压缩，首稿 8 月 31 日。

- [DASC](https://arxiv.org/abs/2608.30386)

### 2026-11-27 · WEAVE

递归更新压缩。

- [WEAVE](https://arxiv.org/abs/2611.36893)

### 2026-11-30 · PrefixChain

锚点与低秩残差。

- [PrefixChain](https://arxiv.org/abs/2611.40264)

### 2026-12-10 · Premix

多种缓存的依赖图与淘汰。

- [Premix](https://arxiv.org/abs/2612.17776)

## DeepSeek-V4.1-Flash 调研来源

- [2026 年 9 月 10 日 · SGLang](https://www.sglang.io/blog/deepseek-v4.1-flash-kernel-optimization)｜算子和投机验证。同样是四张 GB300，普通解码与模拟接受长度的 DSpark 测试用了两套负载。
- [2026 年 9 月 11 日 · Baseten · CED](https://www.baseten.co/blog/deepseek-v41-flash-more-efficient-prefill-for-coding-agents/)｜输入和输出经过的层不同。11 月 2 日更新。编程智能体反复追加代码，输入和输出的计算成本不能按同一个数估算。
- [2026 年 9 月 17 日（提交） · DeepSeek 技术报告](https://arxiv.org/abs/2609.19969)｜缓存如何压到 890 字节。理解全局 KV 的逻辑大小，才能判断还有多少显存可以留给并发请求。
- [2026 年 9 月 28 日 · SGLang · Beyond Day-0](https://staging.lmsys.org/blog/2026-09-28-deepseek-v41-optimization)｜同一台 H200 上换实现。一组关闭投机解码的对照，能看清短序列和矩阵补齐浪费了多少工作。
- [2026 年 10 月 7 日 · vLLM · 有限回放](https://vllm.ai/blog/2026-10-07-deepseek-v41-flash)｜少算也可能更慢。当剩余的计算很少，CPU 提交算子的时间足以抵消全部收益。
- [2026 年 10 月 9 日（提交） · Adaptive DHiSparse](https://arxiv.org/abs/2610.13708)｜历史记录放在哪里。论文把历史从显存移到主机，在三种输入长度下找到了收益方向的变化。
- [2026 年 10 月 17 日 · DeepSeek · 1017](https://api-docs.deepseek.com/news/news261017/)｜版本分界。后文 Zyphra 的 MI300X 结果明确使用这个版本。
- [2026 年 10 月 22 日 · vLLM Ascend 社区 · #19463](https://github.com/vllm-project/vllm-ascend/issues/19463)｜逐位置接受率。一份 W8A8 用户报告保留了草稿轮数和逐位置计数，可以复算每轮实际产出。
- [2026 年 10 月 23 日 · Inferact 与 vLLM](https://vllm.ai/blog/2026-10-23-deepseek-v41-flash-pd-wide-ep)｜GB300 机架部署。作者把预填充、解码和 CPU 交接分开计时，还构造了输入相同、抵达时间不同的对照。
- [2026 年 11 月 4 日 · Together AI · Polymorphic Inference](https://www.together.ai/blog/polymorphic-inference)｜线上负载变化。服务方披露了 Flash 的解码提速幅度，但没有公布可复现实验的全部条件。
- [2026 年 11 月 4 日 · Together AI · Together Compiler](https://www.together.ai/blog/together-compiler-continual-compilation-for-ai-inference)｜持续编译方法，非独立 Flash 跑分
- [2026 年 11 月 10 日 · Baseten · 1017 Fast](https://www.baseten.co/blog/how-to-make-flash-models-even-faster-optimizing-deepseek-v41-flash-1017-fast/)｜哪些数据可以提前读取。11 月 30 日更新。团队把多路残差计算中的固定权重与上一步的输出分开处理。
- [2026 年 11 月 12 日 · vLLM · Vera Rubin](https://vllm.ai/blog/2026-11-12-deepseek-v41-flash-vera-rubin)｜跨卡共享与路由。同一机架里，前缀缓存和 Engram 查找表走的传输路径不同。
- [2026 年 12 月 1 日（提交） · μSmith](https://arxiv.org/abs/2612.02898)｜单用户解码。论文第 4.2 节追踪了 GB300 上算子之间的等待，包含一项撤销预取反而更快的实验。
- [2026 年 12 月 11 日 · Zyphra](https://www.zyphra.com/our-work/optimizing-deepseek-v4.1-flash-on-amd-mi300x)｜单机部署的反例。八张 MI300X 上，调整副本、分词和专家计算路径都有收益，拆开预填充与解码却发生了回退。
- [2026 年 12 月 14 日 · DeepSeek · 1214](https://api-docs.deepseek.com/news/news261214/)｜工具调用与任务耗时。新版强调并行工具调用。完成任务的时间和模型生成速度需要分别测量。
- [2026 年 12 月 14 日（关联版本） · DeepSeek · 1214 配置](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/config.json)｜1214 架构参数
- [2026 年 12 月 14 日（关联版本） · DeepSeek · 1214 模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)｜1214 权重与采样说明
- [2026 年 12 月 15 日 · Verda · 1214](https://verda.com/blog/deepseek-v4-1-flash-1214)｜托管服务上线及原厂评测转述
- [2026 年 12 月 15 日 · vLLM · Atlas 950](https://vllm.ai/blog/2026-12-15-zero-mismatch-gpu-atlas950-deepseek-v41)｜跨设备正确性。团队把 1017 推理采样与训练前向的数值逐项核对，限定了可以声称完全一致的范围。
- [日期未标注 · DeepInfer · 部署问答](https://github.com/deepseek-ai/DeepInfer/blob/main/doc/inference_deployment_qa.md)｜全局 KV 与滑窗恢复
- [日期未标注 · DeepInfer · 示例配置](https://github.com/deepseek-ai/DeepInfer/blob/main/examples/README.md)｜示例默认版本核对
- [日期未标注 · NVIDIA Dynamo · v1.6.1](https://docs.nvidia.com/dynamo/v1.6.1/recipes/deepseek-v4-1-flash)｜GB200 两种拓扑绑定不同投机配置
- [日期未标注 · vLLM Recipes](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash)｜图像输入路径和版本选择
- [日期未标注 · vLLM Ascend · 部署指南](https://github.com/vllm-project/vllm-ascend/blob/main/docs/source/tutorials/models/DeepSeek-V4.1-Flash.md)｜1017 的量化、图执行和并行组合
- [日期未标注 · SGLang · Cookbook](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/autoregressive/DeepSeek/DeepSeek-V4_1.mdx)｜1214 的昇腾部署与 Engram 权重准备

- [2026 年 11 月 16 日 · NVIDIA · MLPerf Endpoints v1.0](https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-leads-agentic-inference-performance-on-mlperf-endpoints-v1-0)｜Vera Rubin 为临时结果，未指明 1214，不外推至该检查点。

- [2026 年 12 月 16 日（测试） · DGPP · DeepSeek 1214 解码跟踪](https://raw.githubusercontent.com/HawkBearPig/dgpp/master/docs/experiments/flash-1214-decode.md)｜【2026 年 12 月 30 日复核】1214 四机开发实验。33 行提前读页的归约等待仅为局部跟踪，另核实模型卡正式对照。
  - 历史记录｜[2026 年 12 月 16 日（测试） · DGPP · DeepSeek 1214 解码跟踪](https://raw.githubusercontent.com/HawkBearPig/dgpp/master/docs/experiments/flash-1214-decode.md)｜【社区实测】四台 GB10，Engram 提前读、归约等待与同输出核验。
- [2026 年 12 月 23 日（测试） · kr4ckhe4d · DeepSeek 1214 双 AMD 卡](https://raw.githubusercontent.com/kr4ckhe4d/local-llm-benchmarks/main/deepseek-v41-1214.md)｜【社区实测】Radiance 1.83 位衍生模型，代码任务样本不足以证明优势。
- [2026 年 11 月 9 日（首投） · He 与 Cong · Trainium 3 上的 Engram](https://arxiv.org/html/2611.11820v1)｜【组件实测】单 trn3.48xlarge，GPSIMD 查表、完整 Engram 与全模型范围有别，未锁定 1214。
- [日期未标注 · Baseten · DeepSeek Ultrafast 独立引擎](https://raw.githubusercontent.com/basetenlabs/deepseek-ultrafast/main/README.md)｜【工程实测】单一代码提示、跨副本 RDMA 和缓存目录，未指定 1214。
- [2026 年 12 月 2 日（发布） · Fireworks · DeepSeek Flash 1017 Ultra-fast](https://fireworks.ai/blog/ultra-fast-now-generally-available)｜【旧版本对照】仅供任务级计时参考，1017 的加速不写入 1214 实测。

- [日期未标注 · DGPP · 1214 四机模型卡](https://raw.githubusercontent.com/HawkBearPig/dgpp/master/docs/model_cards/DeepSeek-V4.1-Flash-1214.md)｜明确 1589ebaa 官方快照，12 月 17 日单客户端自适应与固定草稿对照。
- [日期未标注 · DGPP · 测试清单](https://raw.githubusercontent.com/HawkBearPig/dgpp/master/docs/benchmarks.md)｜区分 12 月 16 日 MXFP4/FP8 四机与 12 月 20 日 EXL3 社区版本。
- [日期未标注 · DGPP · 权重与模板目录](https://raw.githubusercontent.com/HawkBearPig/dgpp/master/README.md)｜官方 1214 四机模板与衍生量化分别列出。

- [2026 年 12 月 2 日（首投），12 月 17 日（v2 修订） · StratEdit · arXiv 2612.04220](https://arxiv.org/abs/2612.04220)｜【改权重】v2 表 4、图 5b。1214 加 0910 增量，1452 对生成，缩短输出而非内核测速。

## MiniMax-M4 调研来源

- [2026 年 12 月 4 日 · MiniMax · M4 发布](https://www.minimax.io/blog/m4)｜模型参数与上下文窗口
- [2026 年 12 月 4 日 · MiniMax · Forge V2.0](https://www.minimax.io/blog/forge-v2)｜图 7，训练采样侧专家重排，有别于在线服务
- [2026 年 12 月 4 日（提交） · MiniMax · MSA2](https://arxiv.org/abs/2612.07395)｜图 13，注意力内核对照，排除索引和 Top-K
- [2026 年 12 月 6 日（提交） · MiniMax · MFlashKV 论文](https://arxiv.org/abs/2612.09588)｜第 8 节，DeepSWE 闭环回放与取数消融，模拟接受
- [2026 年 12 月 7 日 · MiniMax · MFlashKV 开源](https://www.minimax.io/blog/mflashkv-open)｜存储单位成本与公开组件范围
- [2026 年 12 月 7 日（提交） · MiniMax · M4 技术报告](https://arxiv.org/abs/2612.11484)｜第 2.1、3.1、3.3 节，MSA2、分离部署、功耗及低延迟路径
- [2026 年 12 月 9 日（回复） · MiniMax · MFlashKV #15](https://github.com/MiniMax-AI/MFlashKV/issues/15)｜维护者的 SSD 写入量估算，非实际寿命测试
- [2026 年 12 月 15 日（更新） · MiniMax · MFlashKV 仓库](https://github.com/MiniMax-AI/MFlashKV)｜GPU 主动发起 NVMe I/O 的后端支持，非完整服务栈
- [日期未标注 · MiniMax · MSA 仓库](https://github.com/MiniMax-AI/MSA/blob/main/README.md)｜MSA2 架构和 NVIDIA 社区分支维护范围
- [日期未标注 · MiniMax · M4 仓库](https://github.com/MiniMax-AI/MiniMax-M4/blob/main/README.md?plain=1)｜权重发布状态，核对时 README 仍预告发布

- [2026 年 12 月 6 日 · OceanBase · PowerContext #3064](https://github.com/oceanbase/powercontext/pull/3064)｜M4 智能体输出量分析，明确区分工具运行时与模型指标
- [2026 年 12 月 6 日 · MFlashKV 社区 #2](https://github.com/MiniMax-AI/MFlashKV/issues/2)｜AMD 后端需求讨论，非模型实测
- [2026 年 12 月 7 日 · SGLang 社区 #55925](https://github.com/sgl-project/sglang/issues/55925)｜区分 HiCache 前缀页恢复和 HiSparse 稀疏解码
- [2026 年 12 月 7 日 · SGLang 社区 #55922](https://github.com/sgl-project/sglang/issues/55922)｜External Linker 设备直读提案，页发布与失败处理
- [2026 年 12 月 7 日 · SGLang · HiSparse PR #56069](https://github.com/sgl-project/sglang/pull/56069)｜Kh4L，预填充尾部选块并集预热，未合并，GB10 单测和轨迹，非 M4 整机
- [2026 年 12 月 7 日 · SGLang · HiSparse PR #56070](https://github.com/sgl-project/sglang/pull/56070)｜Kh4L，跨请求跨层 LRU，B100 单元测试，未合并
- [2026 年 12 月 8 日 · vLLM 社区 RFC #72810](https://github.com/vllm-project/vllm/issues/72810)｜按外部提示启动传输，与模型内部前瞻区分
- [2026 年 12 月 8 日 · MFlashKV 社区 PR #9](https://github.com/MiniMax-AI/MFlashKV/pull/9)｜AMD 直接 NVMe 队列传输方案，与本地 HIP 路径分开
- [2026 年 12 月 8 日 · knlp · MFlashKV](https://knlp.io/mflashkv.html)｜CPU 端校验存储重组与展开开销，测试对象为其他模型
- [2026 年 12 月 9 日 · vLLM · PR #72957](https://github.com/vllm-project/vllm/pull/72957)｜ZD-euler，预填充层间显存复用与双事件保护，草案
- [2026 年 12 月 9 日 · vLLM · PR #72958](https://github.com/vllm-project/vllm/pull/72958)｜ZD-euler，M3/M4 块粒度拓扑，按需恢复，草案
- [2026 年 12 月 9 日 · vLLM · PR #72959](https://github.com/vllm-project/vllm/pull/72959)｜ZD-euler，混合路由与 M4 两层前瞻撞槽测试，草案，CUDA 用例跳过
- [2026 年 12 月 9 日 · Dynamo NIXL 社区 #2881](https://github.com/ai-dynamo/nixl/issues/2881)｜讨论数据直达显存与 GPU 发起命令的区别，功能提案
- [2026 年 12 月 9 日 · ROCm MoRI · PR #1187](https://github.com/ROCm/mori/pull/1187)｜稀疏回填与取消后写入保护，修订版未给出模型性能
- [2026 年 12 月 10 日（回复） · MFlashKV · 维护者回复 #13](https://github.com/MiniMax-AI/MFlashKV/issues/13)｜引擎侧缺口，存储映射、缓存调度、图执行和 PD 预热
- [2026 年 12 月 13 日 · MFlashKV 社区 PR #29](https://github.com/MiniMax-AI/MFlashKV/pull/29)｜vLLM、SGLang、TensorRT-LLM 接入原型，前向前后同步存取
- [2026 年 12 月 13 日 · PureLRU · PR #28](https://github.com/MiniMax-AI/MFlashKV/pull/28)｜独立 LRU 管理器，RTX 5090 合成批，非读盘性能
- [2026 年 12 月 14 日 · vLLM Ascend · RFC #25950](https://github.com/vllm-project/vllm-ascend/issues/25950)｜DHX98，8 卡 950DT，M3-MXFP8 容量拐点，不能外推 M4
- [2026 年 12 月 14 日 · vLLM Ascend · PR #25951](https://github.com/vllm-project/vllm-ascend/pull/25951)｜AscendStoreConnector 与多 SSD 后端，12 月 15 日关闭未合并
- [2026 年 12 月 14 日 · vLLM Ascend · PR #25953](https://github.com/vllm-project/vllm-ascend/pull/25953)｜后端选择指南，文档 PR 已关闭
- [2026 年 12 月 14 日 · MFlashKV 社区 · MUSA PR #31](https://github.com/MiniMax-AI/MFlashKV/pull/31)｜本地 NVMe 命令与远程队列隔离提案
- [2026 年 12 月 15 日 · MFlashKV 社区 · HIP PR #33](https://github.com/MiniMax-AI/MFlashKV/pull/33)｜MI355X 本地 4 KiB 随机读，区分 HBM 暂存和请求页就绪
- [2026 年 12 月 17 日 · MFlashKV 社区 #35](https://github.com/MiniMax-AI/MFlashKV/issues/35)｜MoRI UMBP 对接草案，非上线支持
- [2026 年 12 月 17 日 · ROCm MoRI · 路线图 #1250](https://github.com/ROCm/mori/issues/1250)｜先独立验证再接 vLLM，包含故障与取消用例
- [日期未标注 · HYGON-AI · MFlashKV-das](https://github.com/HYGON-AI/MFlashKV-das)｜HCU RoCEv2 传输后端，非 M4 端到端测试
- [日期未标注 · paperMoose · mflashkv-repro](https://github.com/paperMoose/mflashkv-repro)｜其他模型上的前瞻敏感性小实验，仅作方法参考
- [日期未标注 · MFlashKV-UVA · 社区实现](https://github.com/lftxd1/MFlashKV-UVA)｜Triton UVA 主机内存路径，Qwen4 适配，非 M4 数据
- [日期未标注 · SaladDay · Qwen4-MFlashKV](https://github.com/SaladDay/qwen4-mflashkv)｜SGLang 独立移植，上一 token 查询预取，解码与全流程反例
- [2026 年 12 月 8 日 · MSA · nv_dev PR #35](https://github.com/MiniMax-AI/MSA/pull/35)｜MSA v1 的 Q8KV4 预填充，与 M4 的 MSA2 区分
- [日期未标注 · MSA · nv_dev 分支说明](https://raw.githubusercontent.com/MiniMax-AI/MSA/nv_dev/README.md)｜此次读取的文档主要描述 v1 与 M3.1，不能据此确认 M4 端到端支持

## Qwen4-35B-A3B 调研来源

- [日期未标注 · SGLang · 部署手册](https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B)｜第 2.7 节对照同卡两种放置方式，给出含预填充的吞吐和峰值显存。
- [2026 年 12 月 3 日（仓库创建） · 阿里通义 · Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)｜30 层线性注意力和 10 层稀疏注意力交错，模型另有按相邻词元组合查找的嵌入表。
- [日期未标注 · 阿里通义 · config.json](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/config.json)｜核对 layer_types、indexer_budget，仅用于解释结构和估算工作量。
- [日期未标注 · vLLM · Qwen4-35B-A3B](https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B)｜区分 NVFP4 键值与 FP8 索引缓存，说明自动长度上限。
- [日期未标注 · TokenSpeed · Model recipes](https://lightseek.org/tokenspeed/recipes/models)｜部署入口，未用作跨框架吞吐对照。

- [2026 年 12 月 11 日（Issue 创建） · SGLang · Blackwell 性能跟踪 #57311](https://github.com/sgl-project/sglang/issues/57311)｜单卡 AgentX 与多项提案，状态和基线各异，不累加。
- [2026 年 12 月 4 日（PR 首帖） · SGLang · PR #55441（未合并）](https://github.com/sgl-project/sglang/pull/55441)｜Qwen4-35B-A3B-FP8 单 B300、64 并发，0.9 与 0.4 递推状态预算对照，每组一次。

- [2026 年 12 月 11 日（首投） · Yadav 等 · Qwen4 单卡四引擎对照](https://arxiv.org/html/2612.17856v1)｜【2026 年 12 月 30 日复核】表 3、4 的三套官方 FP8 测试使用 96ea0a8，llama.cpp 为 Q8_0 转换，不合并。
  - 历史记录｜[2026 年 12 月 11 日（首投） · Yadav 等 · Qwen4 单卡四引擎对照](https://arxiv.org/html/2612.17856v1)｜【论文实测】H100 NVL，表 3、4 对照工作负载、并发与草稿开关，GGUF 和 FP8 有差异。
- [日期未标注 · KTransformers · Qwen4 CPU 专家与主机 PLE](https://raw.githubusercontent.com/kvcache-ai/ktransformers/main/doc/en/Qwen4-35B-A3B.md)｜【部署说明】KT 与匹配的 SGLang 分支，BF16 和 FP8 主机内存需求，文本路径。
- [2026 年 12 月 4 日（发布） · LiteRT 社区 · Qwen4 本地部署](https://huggingface.co/blog/litert-community/qwen4-in-litertlm)｜【部署说明】12 月 15 日补充小文件版本。可配窗口不等于满窗性能。
- [2026 年 12 月 9 日（测试） · qjet · 百万词元分层缓存](https://raw.githubusercontent.com/mkyt/qjet/main/docs/models/qwen4-35b-a3b.md)｜【社区实测】RTX 5090，针测试 7/8，分开首字与稳态解码。
- [2026 年 12 月 24 日（更新） · Gufo · Strix Halo 的 Qwen4 对照](https://raw.githubusercontent.com/gufo-org/gufo/main/docs/internal/models/qwen4-35b-a3b/BENCHMARKS.md)｜【社区实测】两引擎数据不同日，适合核对长短提示差异，不作严格版本对齐结论。
- [2026 年 12 月 29 日（发帖） · llama.cpp 社区 · RTX 5060 Laptop 对照](https://github.com/ggml-org/llama.cpp/discussions/36221)｜【社区实测】上下文上限、推理开关及草稿不同。内存页重新读入是独立观察。
- [日期未标注 · xian-yu-zhao · 8GB 测试脚本和记录](https://raw.githubusercontent.com/xian-yu-zhao/qwen4-8gb-bench/main/README.md)｜【复现材料】区分冷启动、计数和 Python，样本数小。
- [日期未标注 · MFlashKV-UVA · Qwen4 外挂预测路由器](https://raw.githubusercontent.com/lftxd1/MFlashKV-UVA/main/README.md)｜【社区实测】AWQ 主干、额外路由、INT8 冷库，百万长度解码与检索测试长度不同。

- [2026 年 12 月 11 日（首投） · LuckySpec · arXiv 2612.19204](https://arxiv.org/abs/2612.19204)｜【衍生版】第 6–7 页和附录 C。L4 上 UD-Q4_K_M，涉及专家裁剪与质量取舍。
- [2026 年 12 月 17 日（首投） · TwinCore · arXiv 2612.28716](https://arxiv.org/abs/2612.28716)｜【直接对照】官方 FP8，表 5–6 与第 9 页，饱和负载 15 和 23 GiB 结论反转。
- [2026 年 12 月 24 日（首投） · PlateauTree · arXiv 2612.40521](https://arxiv.org/abs/2612.40521)｜【负收益】表 7，Ascend 950DT TP1，MMMU 256 词元上限，稀疏专家扇出拖慢验证。
- [2026 年 12 月 25 日（首投） · DSpine2 · arXiv 2612.42290](https://arxiv.org/abs/2612.42290)｜【指标限定】表 3 的接受长度来自真实目标验证，表 5 倍率依公式 4 推算。
- [2026 年 12 月 23 日（首投） · TurboDecode · arXiv 2612.43779](https://arxiv.org/abs/2612.43779)｜【衍生版】表 5，单 B200、NVFP4，限制为高复用编辑任务，SWE-Lite 逐位一致 221/300。

## GLM-5.4 调研来源

- [2026 年 12 月 23 日 · Inferact 与 vLLM · GLM-5.4](https://vllm.ai/blog/2026-12-23-glm54-day0)｜Inferact 与 vLLM 解释双缓存和专用解码路径，并按并发报告步时。
- [2026 年 12 月 1 日（仓库创建） · 智谱 · GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)｜26 层前段、28 层循环体和 24 层尾段，循环体执行两遍。
- [日期未标注 · 智谱 · config.json](https://huggingface.co/zai-org/GLM-5.4/blob/e123c583d8cea643b7fec941d9b4b925a4ca4c2b/config.json)｜核对 loop_cycles、loop_swa_window，仅用于解释结构和估算工作量。
- [日期未标注 · vLLM · GLM-5.4](https://recipes.vllm.ai/zai-org/GLM-5.4)｜核对循环模型的启动参数和部署入口。
- [日期未标注 · TokenSpeed · Model recipes](https://lightseek.org/tokenspeed/recipes/models)｜部署入口，未用作跨框架吞吐对照。
- [日期未标注 · SGLang · GLM-5.4](https://docs.sglang.io/cookbook/autoregressive/GLM/GLM-5.4)｜核对 SGLang 部署入口，专用解码测试来自 vLLM。

- [2026 年 12 月 23 日 · SGLang 与 Miles · GLM-5.4 首日支持](https://www.sglang.io/blog/glm-5.4-day0-support)｜图 6a、6b、8，草稿步数与负载交互、解码前缀共享和反向缓存复用。

- [2026 年 12 月 2 日（发布） · Fireworks · 循环 Transformer 流水线](https://fireworks.ai/research/pipeline-parallelism-for-looped-transformers)｜【2026 年 12 月 30 日复核】原文明确使用匹配形状的随机权重。撤回正式 GLM-5.4 实测归类，实机调度与拟合结果都不计入发布权重收益。
  - 历史记录｜[2026 年 12 月 2 日（发布） · Fireworks · 循环 Transformer 流水线](https://fireworks.ai/research/pipeline-parallelism-for-looped-transformers)｜【工程实测】图 8、9，4 张 GB300，双请求交错实测与更宽流水段的拟合估计分开。
- [日期未标注 · TheNetEagle · GLM-5.4 的 GB10 稀疏内核适配](https://raw.githubusercontent.com/TheNetEagle/glm54-gb10/main/README.md)｜【实现说明】SM12x 返回输出和对数归一化项，配套分片合并测试。
- [2026 年 12 月 24 日（发帖） · NVIDIA 开发者论坛 · GLM-5.4 八机社区部署](https://forums.developer.nvidia.com/t/glm-5-4-nvfp4-running-on-8x-dgx-spark-19-20-tok-s-patches-recipe/393484)｜【社区实测】RadixArk NVFP4，TP8，非官方性能保证。

## Hy4.1-flash 调研来源

- [2026 年 12 月 23 日 · SGLang · 混元部署](https://www.sglang.io/blog/hy4.1-flash-day0-support)｜按精度比较解码速率，并报告分离部署对首字和流式输出的相反影响。
- [2026 年 12 月 22 日（仓库创建） · 腾讯混元 · Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)｜DFly2.1 共享目标模型的稀疏历史。模型卡用 1∶3 概括布局，配置逐层统计为 12 层稀疏、30 层滑窗，规划缓存采用逐层值。
- [日期未标注 · 腾讯混元 · config.json](https://huggingface.co/tencent/Hy4.1-flash/blob/e08355106a4203e212bc512c809912a28d2509ff/config.json)｜核对 layer_types、index_topk，仅用于解释结构和估算工作量。
- [日期未标注 · vLLM · Hy4.1-flash](https://recipes.vllm.ai/tencent/Hy4.1-flash)｜核对混元部署路径，性能对照来自 SGLang。
- [日期未标注 · SGLang · Hy4.1-flash 部署手册](https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4.1-flash)｜区分 B300 单请求验证与 GB300 高并发测试。

- [2026 年 12 月 27 日（测试） · TandemEngine · Hy4.1 单机部署](https://raw.githubusercontent.com/TandemLLM/TandemEngine/main/docs/hy4.1-flash.md)｜【社区实测】GB10，EXL3 3.56 bpw，SSD 行缓存和 DFly2.1。
- [日期未标注 · TandemLLM · TandemEngine 发布说明](https://raw.githubusercontent.com/TandemLLM/TandemEngine/main/README.md)｜【实现说明】0.26.0 的混元权重、并发和预填充表。
- [日期未标注 · Basalt · Hy4.1 异构双卡](https://raw.githubusercontent.com/jesdga95/basalt/main/docs/models/hy41-flash.md)｜【社区实测】NVFP4、FP16 KV，5090 增配 5060 Ti 的长提示反例。
- [日期未标注 · Basalt · Hy4.1 精度验证](https://raw.githubusercontent.com/jesdga95/basalt/main/docs/precision/hy41-flash.md)｜【校验方法】比较 BF16 参考与混合量化的逐词元输出分布，非服务压测。

## ERNIE-5.5-Flash-Preview 调研来源

- [2026 年 11 月 24 日 · 百度与 vLLM · FlashIndexer](https://vllm.ai/blog/2026-11-24-ernie-5-5-flash-preview)｜百度与 vLLM 解释 FlashIndexer、量化感知训练及推理时的专家格式。
- [2026 年 11 月 23 日（仓库创建） · 百度文心 · ERNIE-5.5-Flash-Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview)｜43 层里有 37 层重压缩注意力和 6 层词元级稀疏注意力。
- [日期未标注 · 百度文心 · config.json](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/blob/32b76b6af10728554292bfc0f53e5dbb827109b4/config.json)｜核对 compress_ratios、num_experts_per_tok，仅用于解释结构和估算工作量。
- [日期未标注 · SGLang · ERNIE-5.5-Flash-Preview](https://docs.sglang.io/cookbook/autoregressive/Baidu/ERNIE-5.5-Flash)｜区分 Base 和 Preview，跨引擎数据不合并。

- [日期未标注 · Xolotl · ERNIE 5.5 Preview 内存分层](https://raw.githubusercontent.com/Indras-Mirror/Xolotl/main/docs/ERNIE.md)｜【社区实测】4090 加主机和 NVMe，换权重后驻留条件改变，非等价精度消融。
- [日期未标注 · Qwegn · Apple M5 Max 上的 Preview](https://raw.githubusercontent.com/qwegnai/qwegn/main/docs/benchmarks.md)｜【社区实测】区分 Preview 与 Base、QWP Fast 与 Mixed、串行与 DSpark。
- [2026 年 11 月 28 日（测试） · Abyss · ERNIE Preview 低位精度检查](https://raw.githubusercontent.com/zephel01/Abyss/main/docs/MODELS.md)｜【社区实测】RTX 5090，IQ2_XXS，区分文本与中英文回答的分布变化。

- [2026 年 10 月 13 日（首投） · Virtual Head Attention · arXiv 2610.17959](https://arxiv.org/abs/2610.17959)｜【排除】第 6 页训练 ERNIE 风格 30B-A3B，不能替代 Preview。
- [2026 年 10 月 29 日（首投），11 月 2 日（v2 修订） · Multi-View Latent MoE · arXiv 2610.40577](https://arxiv.org/abs/2610.40577)｜【排除】作者来自 ERNIE 团队，未核实 Preview 权重实验。
- [2026 年 11 月 23 日 · 百度与 SGLang · Toward the Decode Limit](https://www.lmsys.org/blog/2026-11-23-ernie55-flash-low-latency)｜Preview FP4，4 张 SM100。1074 和 1310 词元/秒采用模拟接受长度 5.5 和 7.2。

## MiMo-V2.6-Pro-MOPD 调研来源

- [日期未标注 · Aetherix · 并发测试](https://whitepapers.aetherix.com/llm-inference-benchmarks/mimo-v2-6-pro-mopd/dgx-b300/fp4-vllm-tp4-spec7/)｜Aetherix 区分并发实测和长提示估计，使用 FP4、DFlash K=7。
- [2026 年 9 月 27 日（仓库创建） · 小米 · MiMo-V2.6-Pro-MOPD](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD)｜MOPD 是多教师蒸馏后的检查点，模型卡说明它针对工具重复调用做了改进。这里分析该版本的推理成本。
- [日期未标注 · 小米 · config.json](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD/blob/e94b6b4e3b4fb80f7093c87a4c4e26b093dfc66a/config.json)｜核对 hybrid_layer_pattern、sliding_window，仅用于解释结构和估算工作量。

- [2026 年 9 月 27 日 · 小米 · MiMo-V2.6 工具调用重复诊断](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)｜区分工具洪泛和重复调用，分清教师案例与最终 MOPD 检查点结果。

- [2026 年 9 月 28 日（测试） · drowzeys · MiMo MOPD C3 四机部署](https://raw.githubusercontent.com/drowzeys/keys-MiMo-V2.6-Pro-MOPD-C3-Jarrelscy-ARVQ-4-DGX-Sparks-1M-Context/main/README.md)｜【社区实测】四台 GB10，ARVQ 和 NVFP4 混合包，单流代码和散文分报。
- [日期未标注 · Colibri · MiMo V2.6 CPU 与 Vulkan](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/mimo.md)｜【实现说明】Pro 的逐层数值对照只验至 32 层，不迁移 Flash 的测速。

- [2026 年 10 月 8 日（首投） · MiMo-V2.6 · arXiv 2610.11959](https://arxiv.org/abs/2610.11959)｜【训练边界】§5.6 与 §6 是蒸馏及 RL 基础设施，未定位到 Pro-MOPD 线上推理同条件对照。

## Ling-3.3-flash 调研来源

- [日期未标注 · SGLang · 部署手册](https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash)｜部署手册分别记录缓存边界用例和八组流式吞吐对照。
- [2026 年 12 月 24 日（仓库创建） · 蚂蚁百灵 · Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash)｜主干含 63 层 KDA 递推注意力和 9 层 CSA 压缩稀疏注意力，另有独立的 DSpark 草稿权重。
- [日期未标注 · 蚂蚁百灵 · config.json](https://huggingface.co/inclusionAI/Ling-3.3-flash/blob/074dfaeb977591ddd9a86e813f3426e76ac070cc/config.json)｜核对 index_compress_ratio、index_topk，仅用于解释结构和估算工作量。
- [日期未标注 · vLLM · Ling-3.3-flash](https://recipes.vllm.ai/inclusionAI/Ling-3.3-flash)｜使用独立的 DSpark 检查点，需单独准备权重。
- [日期未标注 · InclusionAI · DSpark](https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark)｜说明三层草稿网络、局部窗口和候选上限。

- [2026 年 12 月 26 日（发布） · InclusionAI · Ling-3.3-flash 工程说明](https://developer.ant-ling.com/zh-CN/blogs/ling-3.3-flash)｜【厂商实测】同延迟约束的跨代请求吞吐与 8 卡 H20-3E 单请求输出分开。
- [2026 年 12 月 26 日（测试） · Abyss · Ling-3.3-flash SSD 专家分层](https://raw.githubusercontent.com/zephel01/Abyss/main/docs/MODELS.md)｜【社区实测】速度打开尾部专家跳过，KL 检查关闭，不能合并为无损加速。

## Step-5-Preview 调研来源

- [日期未标注 · SGLang · 部署手册](https://docs.sglang.io/cookbook/autoregressive/StepFun/Step-5-Preview)｜手册按芯片和层说明后端限制，未提供所有布局的同负载排名。
- [2026 年 9 月 20 日（仓库创建） · 阶跃星辰 · Step-5-Preview](https://huggingface.co/stepfun-ai/Step-5-Preview)｜模型卡给出四卡 FP8 的三种并行布局，配置中每个词元从 352 个路由专家中选 8 个。
- [日期未标注 · 阶跃星辰 · config.json](https://huggingface.co/stepfun-ai/Step-5-Preview/blob/364b3b03fed2477aa0953fe855a2c4c8c48ee3cc/config.json)｜核对 moe_num_experts、num_experts_per_tok，仅用于解释结构和估算工作量。
- [日期未标注 · vLLM · Step-5-Preview](https://recipes.vllm.ai/stepfun-ai/Step-5-Preview)｜核对 TP4、TEP4、DEP4 的并行组和每副本并发。

- [2026 年 10 月 14 日 · SGLang 与阶跃星辰 · Step 5 Preview 首日支持](https://www.sglang.io/blog/step-5-preview-day0-support)｜稀疏选块内核、4×GB300 不同并发与吞吐单位、生产路由。
- [日期未标注 · SGLang · Step5 主干源码 step5.py](https://github.com/sgl-project/sglang/blob/main/python/sglang/srt/models/step5.py)｜is_dsa 映射 full_attention，核对索引器和滑窗分支。

- [2026 年 10 月 15 日（发布） · StepFun · Step 5 Preview 架构与训练](https://platform.stepfun.com/blog/inside-step-5-preview)｜【设计分析】图 3，块宽与候选词元预算一起变化，索引节省含估算。
- [日期未标注 · StepFun · 独立最小推理实现](https://huggingface.co/stepfun-ai/Step-5-Preview/raw/main/inference/README.zh.md)｜【功能验证】H200，FP8 八卡与 BF16 十六卡，TP 和 EP 共用进程组。
- [日期未标注 · 0xSero · Step 5 四台 DGX Spark](https://raw.githubusercontent.com/0xSero/Step-5-Preview-Four-Sparks/main/README.md)｜【社区实测】未携带稀疏索引权重，实际运行稠密注意力。

## Kimi K3.1 Pro 调研来源

- [2026 年 12 月 28 日（页面日期） · vLLM Ascend · Kimi K3.1 Pro 部署指南](https://docs.vllm.ai/projects/ascend/en/main/tutorials/models/Kimi-K3.1-Pro.html)｜第 5.3 节池化分离与第 6 节多模态验证，示例代理非生产建议。

- [2026 年 11 月 26 日（发帖） · NVIDIA 开发者论坛 · Kimi K3.1 Pro 的 Hyperflare 移植](https://forums.developer.nvidia.com/t/full-kimi-k3-1-running-on-16x-gb10-cluster/390316)｜【社区实测】16 台 GB10，社区首版按代码和散文分报。
- [日期未标注 · tomascupr · Kimi 单工作站改造](https://raw.githubusercontent.com/tomascupr/dgx-station-recipes/main/kimi-k3.1-pro/README.md)｜【实现说明】专家压缩和裁剪，单机异构内存。
- [2026 年 11 月 12 日（测试） · tomascupr · Kimi 工作站评估](https://raw.githubusercontent.com/tomascupr/dgx-station-recipes/main/kimi-k3.1-pro/RESULTS.md)｜【社区实测】11 月 11–12 日，含草稿步数、首字耗时、与原模型的 Top-1 对照。

## MiniMax-M3.1-Flash 调研来源

- [2026 年 10 月 17 日（仓库创建） · MiniMax · M3.1 Flash 模型卡](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)｜公开权重及社区许可，MSA 与内置 DSpark，区别于 M4。
- [日期未标注 · vLLM · MiniMax M3.1 Flash 配方](https://recipes.vllm.ai/MiniMaxAI/MiniMax-M3.1-Flash)｜MXFP8 稠密层与 NVFP4 专家，按硬件区分 TP 与分离部署。
- [日期未标注 · SGLang · MiniMax M3.1 部署手册](https://docs.sglang.io/cookbook/autoregressive/MiniMax/MiniMax-M3.1)｜区分内置 DSpark 和外部 DFlash2，所查页面安装段仍含 TBD 占位。

- [2026 年 12 月 21 日（发布） · AMD ROCm · MiniMax M3.1 流水并行与解码](https://rocm.blogs.amd.com/artificial-intelligence/m3.1flash-sglang-speculative/README.html)｜【2026 年 12 月 30 日复核】M3.1 Flash 四卡预填充的逐步对照可用，命中约 90%。另测解码峰值用模拟接受长度 3.5，不能当实际接受结果。
  - 历史记录｜[2026 年 12 月 21 日（发布） · AMD ROCm · MiniMax M3.1 流水并行与解码](https://rocm.blogs.amd.com/artificial-intelligence/m3.1flash-sglang-speculative/README.html)｜【厂商实测】MI355X 4P 卡加 4D 卡，输入计入约 90% 缓存命中，分开测峰值。
- [2026 年 10 月 24 日（测试） · TensorSharp · MiniMax M3.1 Flash 与 llama.cpp](https://raw.githubusercontent.com/zhongkaifu/TensorSharp/main/docs/perf/minimax-m3-vs-llama-cpp.md)｜【社区实测】八张 A40 同 GGUF，区分稀疏算子与稠密掩码、执行器与服务。
- [日期未标注 · TensorFold · M3.1 Flash 单机 Metal](https://raw.githubusercontent.com/ashhart/TensorFold/main/docs/recipes/minimax-m3.1-flash.md)｜【部署说明】256 GB M5 Ultra 的衍生权重配方，非 AMD 结果。

- [2026 年 11 月 10 日（首投） · Together Compiler · arXiv 2611.14681](https://arxiv.org/abs/2611.14681)｜【系统组合】图 8 与附录 A，B200 并发 1 的 TP4 和 TP8，非单内核消融。
- [2026 年 11 月 28 日（首投） · Arbora · arXiv 2611.38735](https://arxiv.org/abs/2611.38735)｜【直接对照】表 1、附录第 14–15 页。8 张 H100 单请求对 DFlash2，三轮最快值。
- [2026 年 12 月 10 日（首投） · Tree-MSA · arXiv 2612.16864](https://arxiv.org/abs/2612.16864)｜【训练边界】192K 智能体强化学习的训练阶段，未用作在线服务指标。
- [日期未标注 · FutureMLS Lab · Arbora 实现](https://github.com/FutureMLS-Lab/Arbora)｜核对冻结 DFlash2 与路径评分器的实现及基准，和论文同组实验。
