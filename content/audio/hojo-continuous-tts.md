---
title: "Hojo-TTS-Light V2：连续潜变量与少步扩散"
description: "用配对试听区分生成采样、解码和文本前端问题"
kind: "research"
tags: ["TTS", "Audio VAE", "扩散"]
category: "audio"
updated: "2026-12-31"
sources: ["https://arxiv.org/abs/2612.20795"]
---

Hojo-TTS-Light V2 使用连续 Audio VAE 特征作为自回归模型的预测单位，并利用少步扩散蒸馏降低采样成本。报告提供 1–4 次函数评估的方案。

较少步数往往减少计算，但可能影响韵律、发音或噪声。用相同文本、参考音色、采样条件比较不同步数，同时记录首音频延迟、生成总耗时与实时因子。真实音频经过编码器和解码器的重建质量，用来区分 codec 与生成网络问题。

模型生成错误与数字单位、缩写、实际朗读文本的规范化问题应独立评测。

## 公开来源

- [Hojo-TTS-Light V2 Technical Report](https://arxiv.org/abs/2612.20795)

## 相关主题

- [VAE：从数据学习连续概率表示](../ai/vae.md)
- [Vocos 与 TTS 频域声码器](vocos.md)
- [TTS 质量诊断：不要盲目换模型](tts-quality.md)
- [MOSS-TTS-Nano 与轻量语音合成](moss-tts-nano.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Hojo-TTS-Light V2 Technical Report](../sources/reference-540e9f7c0607/index.md) · 仅登记来源
<!-- SOURCE-ARCHIVE:END -->
