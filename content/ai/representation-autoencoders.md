---
title: "RAE：语义表征作为生成潜空间"
description: "以 DINO、SigLIP、MAE 等表征学习结果训练解码器"
kind: "research"
tags: ["RAE", "视觉", "扩散模型"]
category: "ai"
updated: "2026-12-31"
sources: ["https://arxiv.org/abs/2510.11690", "https://arxiv.org/abs/2601.16208"]
---

RAE 使用已有视觉表征能力的编码器，再训练解码器还原图像，让生成网络在这些特征中工作。与传统低维 VAE 不同，该潜空间可以更宽、更具有语义信息，需要处理较高维表示及生成网络的训练适配。

实验必须分开三个环节：编码是否丢失信息，解码是否足以还原，生成网络能否产生符合数据分布的潜变量。视觉结果不是音频领域已验证的结论；迁移到音频时应额外检查音素、音色、相位和韵律。

## 公开来源

- [Diffusion Transformers with Representation Autoencoders](https://arxiv.org/abs/2510.11690)
- [Scaling Text-to-Image Diffusion Transformers with RAEs](https://arxiv.org/abs/2601.16208)

## 相关主题

- [VAE：从数据学习连续概率表示](vae.md)
- [Vocos 与 TTS 频域声码器](../audio/vocos.md)
- [360°-JEPA：全景视觉表征与几何预测](panoramic-jepa.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Diffusion Transformers with Representation Autoencoders](../sources/arxiv-2510-11690/index.md) · 已保存原文
- [Scaling Text-to-Image Diffusion Transformers with Representation Autoencoders](../sources/arxiv-2601-16208/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
