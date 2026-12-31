---
title: "知识花园"
description: "把零散的技术阅读编译成可持续增长的知识"
---
技术阅读、公开论文、开源实现与一般化实验经验。当前收录 **28 篇主题笔记**，按 8 个领域组织。

每篇笔记尽量回答：它解决什么问题、怎么实现、有哪些证据、适用边界在哪里。可通过搜索、标签、双向链接和分类持续探索。

## [AI 架构与推理](ai/index.md)（8）

- [VAE：从数据学习连续概率表示](ai/vae.md) · 高质量重建、可采样潜空间与真实生成的区别
- [小模型训练：数据质量、覆盖与泛化](ai/training-data-generalization.md) · 区分训练内效果、未见样本、样本效率与计算效率
- [推测解码：用并行验证减少串行推理](ai/speculative-decoding.md) · 草稿模型、目标分布修正与实际加速条件
- [RAE：语义表征作为生成潜空间](ai/representation-autoencoders.md) · 以 DINO、SigLIP、MAE 等表征学习结果训练解码器
- [Prefill、Decode 与 KV Cache](ai/prefill-decode.md) · 辨别 LLM 推理阶段的延迟、带宽和缓存开销
- [ParaTTT：用可更新的权重保存上下文](ai/parattt.md) · 非线性快速权重、并行训练与长上下文边界
- [360°-JEPA：全景视觉表征与几何预测](ai/panoramic-jepa.md) · 旋转一致性不等于动作条件下的世界模型
- [MTP：模型内的多 token 预测](ai/mtp.md) · 复用主模型表示，预测并验证多个位置

## [音频、语音与视频](audio/index.md)（7）

- [Vocos 与 TTS 频域声码器](audio/vocos.md) · 以同一个解码器定位声学预测噪声的来源
- [TTS 质量诊断：不要盲目换模型](audio/tts-quality.md) · 把音质、音素、韵律、数据与流式播放逐层隔离
- [多人音频：说话人分段、分离和识别](audio/speaker-diarization.md) · 按说话人与重叠条件选择处理流程
- [Qwen3-ASR：识别与时间戳是独立能力](audio/qwen3-asr.md) · 精度、延迟、时间戳和长音频处理
- [MOSS-TTS-Nano 与轻量语音合成](audio/moss-tts-nano.md) · 识别音质、文本规范化与播放侧性能的独立问题
- [Voxt：将等待转移到说话期间](audio/low-latency-dictation.md) · 流式识别、预热和最终提交的延迟设计
- [Hojo-TTS-Light V2：连续潜变量与少步扩散](audio/hojo-continuous-tts.md) · 用配对试听区分生成采样、解码和文本前端问题

## [Agent 与上下文](agents/index.md)（3）

- [Pi Agent：最小循环与业务服务边界](agents/pi-agent-runtime.md) · 会话、Run、工具注册、异步事件和并发
- [Agent 上下文管理：原始历史、上下文与决策](agents/context-management.md) · 可恢复压缩、权限证据和 Prompt Cache
- [Agent 的外层学习循环：经验与可复用技能](agents/agent-experience.md) · 将执行、经验提炼、验证与回退分离

## [文档理解与 OCR](document-ai/index.md)（3）

- [Mu-OCR 与多教师 On-Policy 蒸馏](document-ai/multi-teacher-distillation.md) · 对照 SFT 基线和学生当前生成分布
- [模型消除不确定性，规则落实确定性](document-ai/model-rules-pipeline.md) · 文档结构化中的边界、证据和可执行契约
- [文档 OCR：从检测到结构化结果的分层评估](document-ai/document-recognition-evaluation.md) · 整页检测、固定裁剪和端到端验证不能混为一谈

## [教育与学习](education/index.md)（1）

- [AI Tutor：评价教学过程而非仅答案](education/ai-tutor-evaluation.md) · 理解作答、诊断错因、教学策略、迁移测试

## [设计与交互](design/index.md)（3）

- [AI 界面的设计审查与验收](design/ui-design-review.md) · 把审美、交互语义和可复现的工程检查分开
- [程序化视频：从代码到教学动画](design/programmatic-video.md) · 以确定的时间轴组织准确、可编辑的教学画面
- [交互式知识讲解：设计与工程原则](design/interactive-visual-essays.md) · Sam Rose 长串推文与可见评论的实践指南

## [软件工程与实验方法](engineering/index.md)（1）

- [可靠的工程实验：配对对照与回归](engineering/paired-benchmark.md) · 速度、成本和正确性必须在相同任务上同时验证

## [知识管理](methods/index.md)（2）

- [Karpathy 的 LLM Wiki：知识编译而不是重复问答](methods/llm-wiki.md) · 分层 Markdown、增量维护、开源方案选型与发布
- [GraphRAG、LightRAG 与 KAG](methods/graph-rag.md) · 传统检索、关系图谱与形式化推理的差别

## 原始资料

**[原始资料库](sources/index.md)**：31 份已归档原文 / 62 个已登记来源。每篇文章均连接到原始出处、归档状态与相关知识。

## 如何使用

[知识库方法](methods/llm-wiki.md) · [更新记录](log.md) · [在 GitHub 修改](https://github.com/xhwSkhizein/knowledge-base)
