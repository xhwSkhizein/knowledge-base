---
title: "TTS 质量诊断：不要盲目换模型"
description: "把音质、音素、韵律、数据与流式播放逐层隔离"
kind: "practice"
tags: ["TTS", "评估", "训练数据"]
category: "audio"
updated: "2026-12-31"
sources: ["https://arxiv.org/abs/2306.00814", "https://arxiv.org/abs/2612.20795", "https://github.com/QwenLM/Qwen3-ASR"]
---

通用诊断流程：

1. 原始参考音频与 codec 重建对照，定位表示/解码器信息损失。
2. 同一个解码器输入真实和预测特征，对比生成网络。
3. 不改变声学模型，检查输入实际朗读文本：数字、缩写、单位、多音字、标点及空格。
4. 分离训练集内、未见句子、跨语言/技术类长短句，比较发音与自然度；不能只测试训练文本。
5. 同一批次用实际听感、ASR CER/WER 与时间对齐辅助评价；ASR 错识别不必然意味着合成失误。
6. 比较完整音频与串流播放，检查缓冲、格式、切块连续性。

若重建质量好而生成质量不佳，扩大码本、提高采样率或换解码器未必是有效方向。更大的训练集如果重复、错误或覆盖不足，也不保证泛化。每次只改变一项因素并进行配对对照。以上是一般化实验设计。

## 公开来源

- [Vocos](https://arxiv.org/abs/2306.00814)
- [Hojo TTS](https://arxiv.org/abs/2612.20795)
- [Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR)

## 相关主题

- [Vocos 与 TTS 频域声码器](vocos.md)
- [Hojo-TTS-Light V2：连续潜变量与少步扩散](hojo-continuous-tts.md)
- [MOSS-TTS-Nano 与轻量语音合成](moss-tts-nano.md)
- [可靠的工程实验：配对对照与回归](../engineering/paired-benchmark.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Vocos: Closing the gap between time-domain and Fourier-based neural vocoders for high-quality audio synthesis](../sources/reference-cd9267df7e32/index.md) · 仅登记来源
- [Hojo-TTS-Light V2 Technical Report](../sources/reference-540e9f7c0607/index.md) · 仅登记来源
- [QwenLM/Qwen3-ASR / README.md](../sources/qwenlm-qwen3-asr/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
