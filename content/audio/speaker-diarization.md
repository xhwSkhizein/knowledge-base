---
title: "多人音频：说话人分段、分离和识别"
description: "按说话人与重叠条件选择处理流程"
kind: "concept"
tags: ["ASR", "Diarization", "语音分离"]
category: "audio"
updated: "2026-12-31"
sources: ["https://github.com/pyannote/pyannote-audio", "https://github.com/QwenLM/Qwen3-ASR"]
---

Diarization 标注谁在什么时间说话；Separation 将混合录音恢复为不同声音的波形；ASR 识别文字。很少重叠时，分段结合 ASR 通常简单直接；多人同时发声时可能需要分离或重叠语音识别。

SPEAKER_00 通常仅是当前录音内的匿名编号，不代表跨录音身份识别。评价应包括说话人错误率、转录错误率、重叠语音表现和错分；身份验证必要时单独评价。

## 公开来源

- [pyannote.audio](https://github.com/pyannote/pyannote-audio)
- [Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR)

## 相关主题

- [Qwen3-ASR：识别与时间戳是独立能力](qwen3-asr.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [pyannote/pyannote-audio / README.md](../sources/pyannote-pyannote-audio/index.md) · 已保存原文
- [QwenLM/Qwen3-ASR / README.md](../sources/qwenlm-qwen3-asr/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
