---
title: "Qwen3-ASR：识别与时间戳是独立能力"
description: "精度、延迟、时间戳和长音频处理"
kind: "research"
tags: ["ASR", "Qwen", "强制对齐"]
category: "audio"
updated: "2026-12-31"
sources: ["https://github.com/QwenLM/Qwen3-ASR", "https://github.com/moona3k/mlx-qwen3-asr"]
---

Qwen3-ASR 提供 0.6B 与 1.7B 识别模型以及独立 Qwen3-ForcedAligner-0.6B。ASR 解决说了什么，强制对齐解决这些词在何时出现。只需要纯文本时不一定要运行对齐模型。

处理长音频时合理切分，记录每段原始时间偏移，处理重叠边界，异常单段重试再合并。评测同时报告 CER/WER、实际时间、音频时长、对齐开销、冷启动与热推理。不能把作者在某 GPU 上的速度直接外推到其他设备与引擎。

## 公开来源

- [Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR)
- [Apple Silicon MLX 实现](https://github.com/moona3k/mlx-qwen3-asr)

## 相关主题

- [Voxt：将等待转移到说话期间](low-latency-dictation.md)
- [多人音频：说话人分段、分离和识别](speaker-diarization.md)
- [可靠的工程实验：配对对照与回归](../engineering/paired-benchmark.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [QwenLM/Qwen3-ASR / README.md](../sources/qwenlm-qwen3-asr/index.md) · 已保存原文
- [moona3k/mlx-qwen3-asr / README.md](../sources/moona3k-mlx-qwen3-asr/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
