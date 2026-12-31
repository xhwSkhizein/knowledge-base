---
title: "GraphRAG、LightRAG 与 KAG"
description: "传统检索、关系图谱与形式化推理的差别"
kind: "concept"
tags: ["RAG", "知识图谱", "检索"]
category: "methods"
updated: "2026-12-31"
sources: ["https://github.com/microsoft/graphrag", "https://github.com/HKUDS/LightRAG", "https://github.com/OpenSPG/KAG"]
---

传统 RAG 常用关键词或向量匹配召回文本片段。GraphRAG 从来源抽取实体与关系，构建图的社群或其他结构以支持全局与局部问题。LightRAG 结合图结构与不同层次的检索，强调效率和知识增量。KAG 侧重专业领域的结构化知识与逻辑形式引导的检索推理。

图谱本身依赖抽取质量；错误实体和边可能传播错误。成本包括建图、更新、检索和上下文消耗。对于小型人工可浏览 Wiki，首先用清晰 Markdown 和来源链接；当跨文档实体关系和复杂检索成为瓶颈，再用真实问题集比较这些方法。

## 公开来源

- [Microsoft GraphRAG](https://github.com/microsoft/graphrag)
- [LightRAG](https://github.com/HKUDS/LightRAG)
- [KAG](https://github.com/OpenSPG/KAG)

## 相关主题

- [Karpathy 的 LLM Wiki：知识编译而不是重复问答](llm-wiki.md)
- [Agent 上下文管理：原始历史、上下文与决策](../agents/context-management.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [microsoft/graphrag / README.md](../sources/microsoft-graphrag/index.md) · 已保存原文
- [HKUDS/LightRAG / README.md](../sources/hkuds-lightrag/index.md) · 已保存原文
- [OpenSPG/KAG / README.md](../sources/openspg-kag/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
