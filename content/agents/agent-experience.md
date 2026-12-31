---
title: "Agent 的外层学习循环：经验与可复用技能"
description: "将执行、经验提炼、验证与回退分离"
kind: "practice"
tags: ["Agent", "Memory", "Skills"]
category: "agents"
updated: "2026-12-31"
sources: ["https://x.com/fishwowatera/status/2137549427598627253", "https://github.com/openai/codex/blob/main/codex-rs/memories/README.md"]
---

内层循环执行任务；外层循环从历史中抽取经验，维护策略、工具和技能，并验证改动。持久化经验不等同于更新基础模型权重。关键经验必须有原始证据、适用条件、失败反例与版本；不能因为一次成功就自动形成全局规则。

分阶段实现：只记录可观察事实 → 提出经验候选 → 在独立任务验证 → 审批或回退。不要把未验证的模型总结混入可信系统指令。评价重点应是新案例成功率、成本和回退率，而非积累了多少记忆。

## 公开来源

- [Agent RSI 02 讨论](https://x.com/fishwowatera/status/2137549427598627253)
- [Codex Memories](https://github.com/openai/codex/blob/main/codex-rs/memories/README.md)

## 相关主题

- [Agent 上下文管理：原始历史、上下文与决策](context-management.md)
- [Karpathy 的 LLM Wiki：知识编译而不是重复问答](../methods/llm-wiki.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Agent RSI 02：Memory 进化与 Skill 工作流——从第一性原理看前沿 Coding Agent 的记忆自进化架构](../sources/reference-47a24572e326/index.md) · 仅登记来源
- [openai/codex / codex-rs/memories/README.md](../sources/openai-codex/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
