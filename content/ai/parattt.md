---
title: "ParaTTT：用可更新的权重保存上下文"
description: "非线性快速权重、并行训练与长上下文边界"
kind: "research"
tags: ["TTT", "记忆", "LLM"]
category: "ai"
updated: "2026-12-31"
sources: ["https://arxiv.org/html/2610.38255v3", "https://www.liquid.ai/blog/parattt"]
---

Transformer 通过保留历史 K/V 表征访问上下文。Test-Time Training (TTT) 在推理时随着输入更新记忆模块的快速权重，再通过网络计算读取。ParaTTT 尝试用迭代纠偏估计内部更新轨迹，缓解非线性记忆模块的训练序列依赖。

与 VAE 不同：VAE 学习数据的潜在表示；TTT 更新的是处理当前序列的权重。固定大小的推理状态不保证训练显存更小或检索能力更强。论文中不同任务的效果存在差异；应同时比较长文本检索、推理延迟和训练成本。

## 公开来源

- [ParaTTT 论文](https://arxiv.org/html/2610.38255v3)
- [Liquid AI 技术文章](https://www.liquid.ai/blog/parattt)

## 相关主题

- [VAE：从数据学习连续概率表示](vae.md)
- [Prefill、Decode 与 KV Cache](prefill-decode.md)
- [Agent 上下文管理：原始历史、上下文与决策](../agents/context-management.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [ParaTTT: Parallelizing Test-Time Training Layers with Deep Memories](../sources/arxiv-2610-38255/index.md) · 已保存原文
- [Liquid AI：ParaTTT 技术文章](../sources/reference-d33a654d8c07/index.md) · 仅登记来源
<!-- SOURCE-ARCHIVE:END -->
