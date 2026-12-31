---
title: "MOSS-TTS-Nano 与轻量语音合成"
description: "识别音质、文本规范化与播放侧性能的独立问题"
kind: "research"
tags: ["TTS", "端侧", "文本规范化"]
category: "audio"
updated: "2026-12-31"
sources: ["https://github.com/OpenMOSS/MOSS-TTS-Nano"]
---

MOSS-TTS-Nano 面向轻量语音合成，公开仓库提供语音克隆和 CPU 推理等能力。

比较轻量 TTS 时应检查汉语、英语、中英混读、技术名词、数字单位、长文断句和音色稳定性。编号与普通数值分别处理：例如产品序列号常按数字逐位读取，普通数量则自然表达。避免全局字符串替换造成上下文错误。

完整音频干净不代表流式播放一定正确。分别验证模型输出、分帧、网络传输、缓冲、音频采样格式和播放器连续性。

## 公开来源

- [OpenMOSS/MOSS-TTS-Nano](https://github.com/OpenMOSS/MOSS-TTS-Nano)

## 相关主题

- [Hojo-TTS-Light V2：连续潜变量与少步扩散](hojo-continuous-tts.md)
- [TTS 质量诊断：不要盲目换模型](tts-quality.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [OpenMOSS/MOSS-TTS-Nano / README.md](../sources/openmoss-moss-tts-nano/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
