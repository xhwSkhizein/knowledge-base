---
title: "AI 架构与推理"
description: "AI 架构与推理：知识主题目录"
---
[返回知识索引](../index.md)

- [VAE：从数据学习连续概率表示](vae.md) · 高质量重建、可采样潜空间与真实生成的区别
- [小模型训练：数据质量、覆盖与泛化](training-data-generalization.md) · 区分训练内效果、未见样本、样本效率与计算效率
- [推测解码：用并行验证减少串行推理](speculative-decoding.md) · 草稿模型、目标分布修正与实际加速条件
- [RAE：语义表征作为生成潜空间](representation-autoencoders.md) · 以 DINO、SigLIP、MAE 等表征学习结果训练解码器
- [Prefill、Decode 与 KV Cache](prefill-decode.md) · 辨别 LLM 推理阶段的延迟、带宽和缓存开销
- [ParaTTT：用可更新的权重保存上下文](parattt.md) · 非线性快速权重、并行训练与长上下文边界
- [360°-JEPA：全景视觉表征与几何预测](panoramic-jepa.md) · 旋转一致性不等于动作条件下的世界模型
- [MTP：模型内的多 token 预测](mtp.md) · 复用主模型表示，预测并验证多个位置
