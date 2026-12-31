---
title: "推测解码：用并行验证减少串行推理"
description: "草稿模型、目标分布修正与实际加速条件"
kind: "concept"
tags: ["LLM", "推理", "Speculative Decoding"]
category: "ai"
updated: "2026-12-31"
sources: ["https://arxiv.org/abs/2211.17192", "https://docs.vllm.ai/en/latest/features/spec_decode/"]
---

普通自回归生成 K 个 token 需要 K 次顺序解码。推测解码让更便宜的草稿模型先预测多个 token，再由目标模型一次前向验证同一序列的多个位置。这里的 K 个位置不等价于 K 个独立请求。

匹配的前缀可以保留；拒绝时按目标与草稿分布的差异修正。在满足算法条件时，结果保持目标模型的采样分布。KV cache 中不应保留未通过验证的候选状态。

收益由草稿成本、接受长度、验证开销和批量负载共同决定。端到端延迟与高并发吞吐不能混为一谈。建议测量接受长度、真实耗时、硬件、精度、输出质量，而非只看单次 forward。

## 公开来源

- [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)
- [vLLM 推测解码](https://docs.vllm.ai/en/latest/features/spec_decode/)

## 相关主题

- [MTP：模型内的多 token 预测](mtp.md)
- [Prefill、Decode 与 KV Cache](prefill-decode.md)
- [可靠的工程实验：配对对照与回归](../engineering/paired-benchmark.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Fast Inference from Transformers via Speculative Decoding](../sources/arxiv-2211-17192/index.md) · 已保存原文
- [vLLM Speculative Decoding 文档](../sources/reference-e944a49aa351/index.md) · 仅登记来源
<!-- SOURCE-ARCHIVE:END -->
