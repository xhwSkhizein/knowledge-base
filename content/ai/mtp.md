---
title: "MTP：模型内的多 token 预测"
description: "复用主模型表示，预测并验证多个位置"
kind: "concept"
tags: ["LLM", "MTP", "推理"]
category: "ai"
updated: "2026-12-31"
sources: ["https://arxiv.org/abs/2412.19437", "https://arxiv.org/abs/2211.17192"]
---

Multi-Token Prediction 在训练阶段增加后续 token 的预测目标。DeepSeek-V3 的 MTP 模块利用主干表示和下一 token 的 embedding，按深度逐步预测更远位置。训练使用的模块深度、推理时选用的草稿步数与实际接受长度是不同概念。

传统推测解码可能使用单独的草稿 LLM；MTP 可以复用主模型中间表示作为低成本预测来源。无论草稿如何得到，验证以及拒绝后的修正仍然决定最终输出分布。对草稿长度、KV 缓存分配和调度的具体实现应以推理引擎版本为准。

## 公开来源

- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)
- [推测解码原论文](https://arxiv.org/abs/2211.17192)

## 相关主题

- [推测解码：用并行验证减少串行推理](speculative-decoding.md)
- [Prefill、Decode 与 KV Cache](prefill-decode.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [DeepSeek-V3 Technical Report](../sources/reference-de539966b9f5/index.md) · 仅登记来源
- [Fast Inference from Transformers via Speculative Decoding](../sources/arxiv-2211-17192/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
