---
title: "Mu-OCR 与多教师 On-Policy 蒸馏"
description: "对照 SFT 基线和学生当前生成分布"
kind: "research"
tags: ["OCR", "蒸馏", "LoRA"]
category: "document-ai"
updated: "2026-12-31"
sources: ["https://github.com/AndyLiuYS-AI/Mu-OCR", "https://arxiv.org/abs/2106.09685"]
---

与只在静态标签上监督学生的方式相比，On-Policy 蒸馏强调学生自身当前生成分布及教师提供的监督，使教师针对实际出现的问题提供信号。多个教师可以有不同优势，但并不必然正确或一致。

先固定训练基座、数据、验证集、预算，完成监督微调基线，再引入教师反馈。评价必须独立于训练集，并覆盖真实目标文档。LoRA 冻结大部分参数并在选定层训练低秩增量，降低参数调整开销，但不自动保证准确率提高。

## 公开来源

- [Mu-OCR](https://github.com/AndyLiuYS-AI/Mu-OCR)
- [LoRA](https://arxiv.org/abs/2106.09685)

## 相关主题

- [文档 OCR：从检测到结构化结果的分层评估](document-recognition-evaluation.md)
- [小模型训练：数据质量、覆盖与泛化](../ai/training-data-generalization.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [AndyLiuYS-AI/Mu-OCR / README.md](../sources/andyliuys-ai-mu-ocr/index.md) · 已保存原文
- [LoRA: Low-Rank Adaptation of Large Language Models](../sources/reference-cae140a2c5e7/index.md) · 仅登记来源
<!-- SOURCE-ARCHIVE:END -->
