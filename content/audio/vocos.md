---
title: "Vocos 与 TTS 频域声码器"
description: "以同一个解码器定位声学预测噪声的来源"
kind: "practice"
tags: ["TTS", "Vocos", "声码器"]
category: "audio"
updated: "2026-12-31"
sources: ["https://arxiv.org/abs/2306.00814", "https://github.com/gemelo-ai/vocos"]
---

声码器将声学表示恢复为波形。Vocos 直接预测频域系数，通过逆短时傅里叶变换恢复波形，避免传统完整时域上采样路线。幅度和相位仍需足够准确。

诊断实验：1. 提取真实音频特征，用固定声码器重建；2. 用学生模型预测的同类特征交给同一个声码器；3. 对比噪声、音素完整性、自然度和音高。真实特征重建好而预测特征效果差时，应优先排查声学预测器和训练分布，而不是盲目更换声码器。该方法是一般化实验设计，不包含私有实验数据。

## 公开来源

- [Vocos 论文](https://arxiv.org/abs/2306.00814)
- [Vocos 开源实现](https://github.com/gemelo-ai/vocos)

## 相关主题

- [VAE：从数据学习连续概率表示](../ai/vae.md)
- [RAE：语义表征作为生成潜空间](../ai/representation-autoencoders.md)
- [TTS 质量诊断：不要盲目换模型](tts-quality.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Vocos: Closing the gap between time-domain and Fourier-based neural vocoders for high-quality audio synthesis](../sources/reference-cd9267df7e32/index.md) · 仅登记来源
- [gemelo-ai/vocos / README.md](../sources/gemelo-ai-vocos/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
