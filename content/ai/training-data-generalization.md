---
title: "小模型训练：数据质量、覆盖与泛化"
description: "区分训练内效果、未见样本、样本效率与计算效率"
kind: "concept"
tags: ["数据", "泛化", "蒸馏"]
category: "ai"
updated: "2026-12-31"
sources: ["https://arxiv.org/abs/2203.15556", "https://arxiv.org/abs/1503.02531", "https://arxiv.org/abs/2106.09685"]
---

深度模型学习数据中可泛化的统计结构。计算效率、优化难度、样本效率、最终能力是不同指标。模型结构不仅可能节约计算，也能改变归纳偏置，从而影响学习效率。

小模型能否完成某一任务取决于任务分布、训练目标、教师质量、标签一致性和模型容量。高质量数据并非单纯数据集大小：应关注覆盖多样性、真实难例、低质量标签与重复。拆分验证集时避免同一模板、同一来源的近重复产生泄漏。

先运行基线、数据量曲线与错误分类，再决定是否扩容或改变结构；不能从某个通用 LLM 的训练规模直接推导出专用任务所需的固定样本数。

## 公开来源

- [Chinchilla: Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556)
- [Knowledge Distillation](https://arxiv.org/abs/1503.02531)
- [LoRA](https://arxiv.org/abs/2106.09685)

## 相关主题

- [Mu-OCR 与多教师 On-Policy 蒸馏](../document-ai/multi-teacher-distillation.md)
- [TTS 质量诊断：不要盲目换模型](../audio/tts-quality.md)
- [可靠的工程实验：配对对照与回归](../engineering/paired-benchmark.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Training Compute-Optimal Large Language Models](../sources/reference-46fd66187ec3/index.md) · 仅登记来源
- [Distilling the Knowledge in a Neural Network](../sources/reference-c31cb77e5fcf/index.md) · 仅登记来源
- [LoRA: Low-Rank Adaptation of Large Language Models](../sources/reference-cae140a2c5e7/index.md) · 仅登记来源
<!-- SOURCE-ARCHIVE:END -->
