---
title: "模型消除不确定性，规则落实确定性"
description: "文档结构化中的边界、证据和可执行契约"
kind: "practice"
tags: ["OCR", "LLM", "结构化"]
category: "document-ai"
updated: "2026-12-31"
sources: ["https://github.com/PaddlePaddle/PaddleOCR", "https://json-schema.org/"]
---

文档结构化需要让模型解决识别不明确的角色、章节、边界、跨页范围和共享材料，再由程序对经过验证的结构做确定性切分、关联、校验及输出。不要让复杂的正则猜测语义，也不要要求 LLM 重写所有已确定的内容。

示例：多个可独立作答的问题可以分别切分；如果它们共用文章、选项或指令且脱离材料无法作答，就应保留共同父题。答案匹配先确定题号、层级、来源位置，程序再按唯一稳定的标识关联。没有明确来源的答案不应通过模型猜测来填充。

长文使用有重叠边界和必要上下文的分窗；对接缝和合并结果做验证。富文本校准仅针对能观察到且影响理解的差异，并保留原文作为证据。将异常场景转成独立回归用例，防止在未见格式上反复打补丁。这是通用设计范式，不是对某一产品的描述。

## 公开来源

- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)
- [JSON Schema](https://json-schema.org/)

## 相关主题

- [文档 OCR：从检测到结构化结果的分层评估](document-recognition-evaluation.md)
- [Agent 上下文管理：原始历史、上下文与决策](../agents/context-management.md)
- [可靠的工程实验：配对对照与回归](../engineering/paired-benchmark.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [PaddlePaddle/PaddleOCR / README.md](../sources/paddlepaddle-paddleocr/index.md) · 已保存原文
- [JSON Schema 官方文档](../sources/reference-320cc6d92fd9/index.md) · 仅登记来源
<!-- SOURCE-ARCHIVE:END -->
