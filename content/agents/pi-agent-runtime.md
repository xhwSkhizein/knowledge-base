---
title: "Pi Agent：最小循环与业务服务边界"
description: "会话、Run、工具注册、异步事件和并发"
kind: "concept"
tags: ["Pi", "Agent", "工具"]
category: "agents"
updated: "2026-12-31"
sources: ["https://github.com/earendil-works/pi", "https://github.com/earendil-works/pi/blob/145f6b3a1f9239e82e587ad60a17290227ae1b55/packages/agent/README.md"]
---

Pi 提供模型调用、Agent 循环与编码助手组件；Agent loop 处理模型输出、工具执行和后续推理。业务服务仍负责会话隔离、持久化、访问控制、配置、调度与并发。

- Session、Run、Message、Event 应具有独立身份。
- 明确每次 Run 可见的模型与工具配置，动态工具 Schema 不能突破权限边界。
- Skills 先提供元数据，按需要加载正文。
- 持久化事件后再确认可重放，避免断线遗失。
- 将框架压力测试与真实 LLM 的限流、TPM 和成本实际测量区分。

这些是面向通用服务的设计建议，不是 Pi 自带业务功能的宣称。

## 公开来源

- [Pi Agent Core 1.12.0 官方文档](https://github.com/earendil-works/pi/blob/145f6b3a1f9239e82e587ad60a17290227ae1b55/packages/agent/README.md)

- [Pi](https://github.com/earendil-works/pi)

## 相关主题

- [Agent 上下文管理：原始历史、上下文与决策](context-management.md)
- [Agent 的外层学习循环：经验与可复用技能](agent-experience.md)
- [可靠的工程实验：配对对照与回归](../engineering/paired-benchmark.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [earendil-works/pi / README.md](../sources/earendil-works-pi/index.md) · 已保存原文
- [Pi Agent Core 1.12.0 — README](../sources/pi-agent-core-1-12-0/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
