---
title: "Prefill、Decode 与 KV Cache"
description: "辨别 LLM 推理阶段的延迟、带宽和缓存开销"
kind: "concept"
tags: ["推理", "KV Cache", "vLLM"]
category: "ai"
updated: "2026-12-31"
sources: ["https://arxiv.org/abs/2309.06180", "https://github.com/vllm-project/vllm"]
---

Prefill 处理整个输入序列并建立每层 K/V 缓存；Decode 每次产生新的 token，需要访问已存在的 K/V。前者常能较好利用矩阵运算并行，后者在小批量场景常受带宽与串行依赖限制，但具体瓶颈需要 profiling。

缓存占用与缓存 token 数、层数、KV 头数、头维度和元素字节数有关。PagedAttention 将缓存按块管理，避免为每个请求预先留出最大长度连续空间。连续批处理旨在提高并发吞吐，并不能保证单个请求首 token 延迟一定下降。

测量区分 TTFT、每 token 延迟、吞吐、并发、上下文长度和用户可见端到端耗时。

## 公开来源

- [PagedAttention](https://arxiv.org/abs/2309.06180)
- [vLLM 官方项目](https://github.com/vllm-project/vllm)

## 相关主题

- [推测解码：用并行验证减少串行推理](speculative-decoding.md)
- [Agent 上下文管理：原始历史、上下文与决策](../agents/context-management.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Efficient Memory Management for Large Language Model Serving with PagedAttention](../sources/arxiv-2309-06180/index.md) · 已保存原文
- [vllm-project/vllm / README.md](../sources/vllm-project-vllm/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
