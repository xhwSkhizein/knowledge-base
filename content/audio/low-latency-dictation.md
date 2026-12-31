---
title: "Voxt：将等待转移到说话期间"
description: "流式识别、预热和最终提交的延迟设计"
kind: "research"
tags: ["ASR", "语音输入", "延迟"]
category: "audio"
updated: "2026-12-31"
sources: ["https://www.sglang.io/blog/voxt-dictation", "https://github.com/AGIHunt/blurt"]
---

语音输入若在停止录音后才开始转录和润色，用户可见等待容易随输入变长。更好的流程在录音期间预热、识别和处理已稳定的前缀，松开按键后只处理剩余部分。

分清可撤回的中间结果和最终提交。最终请求优先，防止迟到的中间结果覆盖它；润色不能改变技术名词、数字、否定和原意。中间反复转录窗口不必然等于真正的有状态流式推理，应区分实现。

衡量松开按键到文本实际插入的时间，不只测单次模型 forward。

## 公开来源

- [Voxt 技术文章](https://www.sglang.io/blog/voxt-dictation)
- [Blurt 开源实现](https://github.com/AGIHunt/blurt)

## 相关主题

- [Qwen3-ASR：识别与时间戳是独立能力](qwen3-asr.md)
- [可靠的工程实验：配对对照与回归](../engineering/paired-benchmark.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Voxt: Extending the Quality-Latency Frontier of Speech Dictation](../sources/reference-37790b7ad351/index.md) · 仅登记来源
- [AGIHunt/blurt / README.md](../sources/agihunt-blurt/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
