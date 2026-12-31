---
title: "Agent 上下文管理：原始历史、上下文与决策"
description: "可恢复压缩、权限证据和 Prompt Cache"
kind: "practice"
tags: ["Agent", "上下文", "Compaction"]
category: "agents"
updated: "2026-12-31"
sources: ["https://x.com/fishwowatera/status/2137102686830899375", "https://github.com/openai/codex/blob/main/codex-rs/memories/README.md", "https://code.claude.com/docs/en/how-claude-code-works", "https://github.com/earendil-works/pi", "https://github.com/earendil-works/pi/blob/145f6b3a1f9239e82e587ad60a17290227ae1b55/packages/agent/README.md"]
---

上下文窗口不等于完整会话。分离：
- 原始历史：完整消息和工具事件，能按 ID 精确回查。
- 当前上下文：针对任务投影、裁剪和压缩后的模型输入。
- 决策笔记：引用原始证据，区分提出、确认、拒绝、撤销。

先只做预算观察及历史回查；再压缩早期大体积工具结果；必要时编译已经完成的对话成检查点。保护用户原始约束、工具调用与结果的配对关系；不能把生成摘要当作用户授权。

频繁修改系统提示或前缀历史可能破坏缓存复用。评价 token、缓存命中率、首 token 延迟、原始证据召回率与决策准确性。原始历史是可恢复的事实记录，摘要和笔记是派生视图。

## 公开来源

- [Pi Agent Core 1.12.0 官方文档](https://github.com/earendil-works/pi/blob/145f6b3a1f9239e82e587ad60a17290227ae1b55/packages/agent/README.md)

- [Context Engineering 文章](https://x.com/fishwowatera/status/2137102686830899375)
- [Codex 记忆实现](https://github.com/openai/codex/blob/main/codex-rs/memories/README.md)
- [Claude Code 运行原理](https://code.claude.com/docs/en/how-claude-code-works)
- [Pi](https://github.com/earendil-works/pi)

## 相关主题

- [Pi Agent：最小循环与业务服务边界](pi-agent-runtime.md)
- [Agent 的外层学习循环：经验与可复用技能](agent-experience.md)
- [Prefill、Decode 与 KV Cache](../ai/prefill-decode.md)
- [Karpathy 的 LLM Wiki：知识编译而不是重复问答](../methods/llm-wiki.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Context Engineering：从拆解 Codex 与 Claude Code Compaction 讲起](../sources/reference-d3e7e7157df8/index.md) · 仅登记来源
- [openai/codex / codex-rs/memories/README.md](../sources/openai-codex/index.md) · 已保存原文
- [Claude Code：How Claude Code works](../sources/reference-2503516b43d1/index.md) · 仅登记来源
- [earendil-works/pi / README.md](../sources/earendil-works-pi/index.md) · 已保存原文
- [Pi Agent Core 1.12.0 — README](../sources/pi-agent-core-1-12-0/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
