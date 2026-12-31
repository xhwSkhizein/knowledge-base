---
title: "Karpathy 的 LLM Wiki：知识编译而不是重复问答"
description: "分层 Markdown、增量维护、开源方案选型与发布"
kind: "method"
tags: ["知识库", "LLM Wiki", "Quartz"]
category: "methods"
updated: "2026-12-31"
sources: ["https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://github.com/micuintus/llm-wiki", "https://github.com/liangdabiao/llm-wiki", "https://github.com/lucasastorian/llmwiki", "https://github.com/ddsyasas/llm-wiki", "https://quartz.jzhao.xyz/", "https://github.com/quartz-community/action", "https://github.com/tobi/qmd"]
---

## 核心方法
传统 RAG 在提问时检索原始资料并临时综合。Karpathy 提议提前增量编译出 Markdown Wiki，让已有知识联系、证据、反例与修订持续积累，而不是每次从零重新推理。这不是代替所有 RAG，而是补充可维护的中间知识层。

三个层次：
- 原始资料：固定证据，不能被摘要覆盖。
- Wiki：可重组主题、概念、项目、比较、综合结论及链接。
- Schema：Agent 维护规则、目录、来源与审核标准。

三个循环：Ingest（增加来源、更新既有主题及交叉引用）、Query（基于已有知识回答、将有价值的综合写回）、Lint（检查矛盾、过时、孤立页和知识空白）。索引表示当前知识地图，追加日志表示历史变化。

## 开源实现比较（2026-12-31）
| 方案 | 特点 | 取舍 |
| --- | --- | --- |
| micuintus/llm-wiki | 轻量 Agent Skill、按需加载维护流程 | 适合作为管理规范参考，无需服务 |
| liangdabiao/llm-wiki | 中文多来源采集及 Quartz 发布 | 更完整、附加运行时和采集复杂度 |
| lucasastorian/llmwiki | Python / Next.js / MCP 应用 | 有上传界面和服务，但初期偏重 |
| ddsyasas/llm-wiki | 本地优先 Wiki 应用 | 可视化和维护功能更多，需要额外运行环境 |
| Quartz | Markdown 静态站生成，搜索、图谱、反向链接、公式 | 单独负责阅读和发布，并不负责事实检验 |

初始选择是方法论、AGENTS.md、可移植 Markdown、Quartz 自动构建和确定性 guard。实际使用发现默认 Quartz 界面会把元数据和关系图放到正文之前，因此阅读层改为小型静态生成器，仍以 Markdown、独立原件及来源清单作为唯一数据源；原 Quartz 配置保留供参考，不再参与 Pages 发布。没有在线模型密钥、数据库或自建服务器。Obsidian 或 Git 可直接编辑。等全文检索确实不足再评估 qmd 等本地混合检索工具。

公开场景与私有原始资料不同：这里的来源层只保存可公开的引用链接与元数据，不搬运私人对话、完整受保护文章或非授权数据。

## 公开来源

- [Karpathy 原始方法](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [micuintus/llm-wiki](https://github.com/micuintus/llm-wiki)
- [liangdabiao/llm-wiki](https://github.com/liangdabiao/llm-wiki)
- [lucasastorian/llmwiki](https://github.com/lucasastorian/llmwiki)
- [ddsyasas/llm-wiki](https://github.com/ddsyasas/llm-wiki)
- [Quartz](https://quartz.jzhao.xyz/)
- [Quartz GitHub Action](https://github.com/quartz-community/action)
- [qmd](https://github.com/tobi/qmd)

## 相关主题

- [Agent 上下文管理：原始历史、上下文与决策](../agents/context-management.md)
- [Agent 的外层学习循环：经验与可复用技能](../agents/agent-experience.md)
- [可靠的工程实验：配对对照与回归](../engineering/paired-benchmark.md)
- [GraphRAG、LightRAG 与 KAG](graph-rag.md)

<!-- SOURCE-ARCHIVE:START -->
## 原始资料档案

- [Andrej Karpathy：LLM Wiki 原始 Gist](../sources/reference-91fc906a9943/index.md) · 仅登记来源
- [micuintus/llm-wiki / README.md](../sources/micuintus-llm-wiki/index.md) · 已保存原文
- [liangdabiao/llm-wiki](../sources/reference-74508b80e75b/index.md) · 仅登记来源
- [lucasastorian/llmwiki / README.md](../sources/lucasastorian-llmwiki/index.md) · 已保存原文
- [ddsyasas/llm-wiki / README.md](../sources/ddsyasas-llm-wiki/index.md) · 已保存原文
- [Quartz 5 官方文档首页](../sources/reference-1d08f13fe152/index.md) · 已保存原文
- [quartz-community/action / README.md](../sources/quartz-community-action/index.md) · 已保存原文
- [tobi/qmd / README.md](../sources/tobi-qmd/index.md) · 已保存原文
<!-- SOURCE-ARCHIVE:END -->
