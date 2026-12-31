---
title: "VAE：从数据学习连续概率表示"
description: "高质量重建、可采样潜空间与真实生成的区别"
kind: "concept"
tags: ["VAE", "表示学习"]
category: "ai"
updated: "2026-12-31"
sources: ["https://arxiv.org/abs/1312.6114", "https://arxiv.org/abs/1711.00937"]
---

普通自编码器编码输入，再重建输入；VAE 学习潜变量的近似后验分布，使用重建和分布约束共同塑造潜空间。Gaussian VAE 的潜变量通常连续；VQ-VAE 则将编码结果映射到离散码本。音频、图像和视频应用对空间、时间和频率信息的需求不同。

潜变量形状不等于最终比特率，高质量重建也不代表生成网络能生成高质量潜变量。诊断时分别测量编码器、解码器、生成网络；不要仅凭端到端输出判断瓶颈。

## 公开来源

- [Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114)
- [Neural Discrete Representation Learning](https://arxiv.org/abs/1711.00937)

## 相关主题

- [RAE：语义表征作为生成潜空间](representation-autoencoders.md)
- [ParaTTT：用可更新的权重保存上下文](parattt.md)
- [Hojo-TTS-Light V2：连续潜变量与少步扩散](../audio/hojo-continuous-tts.md)
- [Vocos 与 TTS 频域声码器](../audio/vocos.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Auto-Encoding Variational Bayes](../sources/reference-c7e0bc3f8888/index.md) · 仅登记来源
- [Neural Discrete Representation Learning](../sources/reference-eee15157ed01/index.md) · 仅登记来源
<!-- SOURCE-ARCHIVE:END -->
