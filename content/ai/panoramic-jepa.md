---
title: "360°-JEPA：全景视觉表征与几何预测"
description: "旋转一致性不等于动作条件下的世界模型"
kind: "research"
tags: ["JEPA", "全景", "机器人"]
category: "ai"
updated: "2026-12-31"
sources: ["https://arxiv.org/html/2612.22573v2", "https://github.com/DeepCybo-PhysAI/360-JEPA"]
---

JEPA 采用潜在表示预测而非要求像素级重建。360°-JEPA 将这一思想用于全景视觉，利用球面几何关系学习观察方向变化下的稳定表示，并构建全景表征评估框架。

全景旋转一致性与实际机器人的平移、遮挡变化、物体操作和动作规划不同。即使视觉编码器在全景测试中表现优异，也无法据此宣称完整机器人世界模型已经解决。应分别评价几何鲁棒性、空间表示、遮挡和动作条件下的预测。

## 公开来源

- [360°-JEPA 论文](https://arxiv.org/html/2612.22573v2)
- [开源实现](https://github.com/DeepCybo-PhysAI/360-JEPA)

## 相关主题

- [RAE：语义表征作为生成潜空间](representation-autoencoders.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [360°-JEPA: Latent Prediction Is All You Need (v2)](../sources/reference-b1a3dd049502/index.md) · 仅登记来源
- [DeepCybo-PhysAI/360-JEPA / README.md](../sources/deepcybo-physai-360-jepa/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
