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
