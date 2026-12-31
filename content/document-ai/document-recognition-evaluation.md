---
title: "文档 OCR：从检测到结构化结果的分层评估"
description: "整页检测、固定裁剪和端到端验证不能混为一谈"
kind: "practice"
tags: ["OCR", "版面分析", "评测"]
category: "document-ai"
updated: "2026-12-31"
sources: ["https://github.com/PaddlePaddle/PaddleOCR", "https://github.com/AndyLiuYS-AI/Mu-OCR"]
---

复杂文档 OCR 包含版面检测、阅读顺序、文字/公式/表格识别以及结构输出。识别裁好的公式不意味着能够在整页发现它或放到准确位置。

评测矩阵：整页检测召回、结构与阅读顺序；固定区域模型识别；端到端结构和来源位置；真实难例（表格、长文、扫描质量、跨页）；单页延迟、吞吐和预后处理成本。

同一批输入、相同精度、环境和阶段才能形成可信速度比较。多数投票或模型高置信度并不等于金标准；关键难例需独立复核。

## 公开来源

- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)
- [Mu-OCR](https://github.com/AndyLiuYS-AI/Mu-OCR)

## 相关主题

- [Mu-OCR 与多教师 On-Policy 蒸馏](multi-teacher-distillation.md)
- [模型消除不确定性，规则落实确定性](model-rules-pipeline.md)
- [可靠的工程实验：配对对照与回归](../engineering/paired-benchmark.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [PaddlePaddle/PaddleOCR / README.md](../sources/paddlepaddle-paddleocr/index.md) · 已保存原文
- [AndyLiuYS-AI/Mu-OCR / README.md](../sources/andyliuys-ai-mu-ocr/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
