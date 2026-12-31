---
title: "可靠的工程实验：配对对照与回归"
description: "速度、成本和正确性必须在相同任务上同时验证"
kind: "method"
tags: ["Benchmark", "回归", "实验"]
category: "engineering"
updated: "2026-12-31"
sources: ["https://www.spec.org/cpu2017/Docs/runrules.html", "https://github.com/mlcommons/inference"]
---

通用方法：冻结一组输入及预期行为，基线和候选使用相同设备、数据、精度、配置、冷/热状态。记录失败与未完成的样本，不只统计成功项。延迟报告中位数、长尾、端到端耗时与吞吐；成本包括实际 API token 与重复请求。

性能优化必须同时检查质量、错误类别和结果结构，尤其是未见数据。避免把缓存命中与真实推理加速混在一起，也不要把某个编码器/裁剪区域的结果外推为完整系统效果。

先用可复现最小实验定位瓶颈，再做尽可能独立的修改，最后运行代表性未见样本和历史回归集。添加回归样本的目的不是让已知测试得到满分，而是保存可泛化的不变量。以上是公开基准规范启发的一般化工程建议。

## 公开来源

- [SPEC CPU 2017 运行与报告规则](https://www.spec.org/cpu2017/Docs/runrules.html)
- [MLPerf Inference](https://github.com/mlcommons/inference)

## 相关主题

- [TTS 质量诊断：不要盲目换模型](../audio/tts-quality.md)
- [文档 OCR：从检测到结构化结果的分层评估](../document-ai/document-recognition-evaluation.md)
- [AI 界面的设计审查与验收](../design/ui-design-review.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [SPEC CPU 2017 Run and Reporting Rules](../sources/reference-29bc9b74199f/index.md) · 仅登记来源
- [mlcommons/inference / README.md](../sources/mlcommons-inference/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
