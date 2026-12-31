---
title: "microsoft/graphrag / README.md"
description: "原始资料存档"
---

[原始资料目录](../index.md)

- 原始链接：[访问原站](https://github.com/microsoft/graphrag)
- **[直接阅读完整原文（Markdown 文本）](original.txt)** · 5,099 字节
- 作者/贡献者：microsoft 项目贡献者
- 固定版本：[原始版本](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/README.md) · `9f837908c0cac04e3673f52db5f64800ac1cadb9`
- 许可：[MIT](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/LICENSE)
- 归档日期：2026-12-31
- SHA-256：`36df9326f1e83343fd46373a2a059093590e4c2ad2256d3ed5de5c5e6e492709`
- 完整度：原始 Markdown 文件字节完整保留；未复制图片、视频及外部链接目标。
- [原仓库完整许可证](LICENSE.txt)

## 摘要与关联知识

- [GraphRAG、LightRAG 与 KAG](../../methods/graph-rag.md)：传统检索、关系图谱与形式化推理的差别

## 原文阅读版

以下是归档 Markdown 的站内阅读版；正文未总结或重写。链接显示与 HTML、媒体、MDN 模板的渲染可能不同。精确原件见上方链接。

# GraphRAG

&gt; [!WARNING]
&gt; GraphRAG is a research project that explores the functional use of graphs to form a targeted context for question answering. Since our first release in July 2024 the capabilities of frontier models have changed dramatically, and our portfolio of research projects has diversified to match. This project is largely in maintenance mode, and won't be accepting new PRs or implementing new features. We'll perform bug fixes and dependency updates as appropriate, particularly to address CVEs as they arise.

👉 [Microsoft Research Blog Post](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/)&lt;br/&gt;
👉 [Read the docs](https://microsoft.github.io/graphrag)&lt;br/&gt;
👉 [GraphRAG Arxiv](https://arxiv.org/pdf/2404.16130)

&lt;div align="left"&gt;
  &lt;a href="https://pypi.org/project/graphrag/"&gt;
    &lt;img alt="PyPI - Version" src="https://img.shields.io/pypi/v/graphrag"&gt;
  &lt;/a&gt;
  &lt;a href="https://pypi.org/project/graphrag/"&gt;
    &lt;img alt="PyPI - Downloads" src="https://img.shields.io/pypi/dm/graphrag"&gt;
  &lt;/a&gt;
  &lt;a href="https://github.com/microsoft/graphrag/issues"&gt;
    &lt;img alt="GitHub Issues" src="https://img.shields.io/github/issues/microsoft/graphrag"&gt;
  &lt;/a&gt;
  &lt;a href="https://github.com/microsoft/graphrag/discussions"&gt;
    &lt;img alt="GitHub Discussions" src="https://img.shields.io/github/discussions/microsoft/graphrag"&gt;
  &lt;/a&gt;
&lt;/div&gt;

## Overview

The GraphRAG project is a data pipeline and transformation suite that is designed to extract meaningful, structured data from unstructured text using the power of LLMs.

To learn more about GraphRAG and how it can be used to enhance your LLM's ability to reason about your private data, please visit the &lt;a href="https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/" target="_blank"&gt;Microsoft Research Blog Post.&lt;/a&gt;

## Quickstart

To get started with the GraphRAG system we recommend trying the [command line quickstart](https://microsoft.github.io/graphrag/get_started/).

## Repository Guidance

This repository presents a methodology for using knowledge graph memory structures to enhance LLM outputs. Please note that the provided code serves as a demonstration and is not an officially supported Microsoft offering.

⚠️ _Warning: GraphRAG indexing can be an expensive operation, please read all of the documentation to understand the process and costs involved, and start small._

## Diving Deeper

- To learn about our contribution guidelines, see [CONTRIBUTING.md](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/CONTRIBUTING.md)
- To start developing _GraphRAG_, see [DEVELOPING.md](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/DEVELOPING.md)
- Join the conversation and provide feedback in the [GitHub Discussions tab!](https://github.com/microsoft/graphrag/discussions)

## Prompt Tuning

Using _GraphRAG_ with your data out of the box may not yield the best possible results.
We strongly recommend to fine-tune your prompts following the [Prompt Tuning Guide](https://microsoft.github.io/graphrag/prompt_tuning/overview/) in our documentation.

## Versioning

Please see the [breaking changes](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/breaking-changes.md) document for notes on our approach to versioning the project.

_Always run `graphrag init --root [path] --force` between minor version bumps to ensure you have the latest config format. Run the provided migration notebook between major version bumps if you want to avoid re-indexing prior datasets. Note that this will overwrite your configuration and prompts, so back them up if necessary._

## Responsible AI FAQ

See [RAI_TRANSPARENCY.md](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/RAI_TRANSPARENCY.md)

- [What is GraphRAG?](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/RAI_TRANSPARENCY.md#what-is-graphrag)
- [What can GraphRAG do?](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/RAI_TRANSPARENCY.md#what-can-graphrag-do)
- [What are GraphRAG’s intended use(s)?](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/RAI_TRANSPARENCY.md#what-are-graphrags-intended-uses)
- [How was GraphRAG evaluated? What metrics are used to measure performance?](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/RAI_TRANSPARENCY.md#how-was-graphrag-evaluated-what-metrics-are-used-to-measure-performance)
- [What are the limitations of GraphRAG? How can users minimize the impact of GraphRAG’s limitations when using the system?](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/RAI_TRANSPARENCY.md#what-are-the-limitations-of-graphrag-how-can-users-minimize-the-impact-of-graphrags-limitations-when-using-the-system)
- [What operational factors and settings allow for effective and responsible use of GraphRAG?](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/RAI_TRANSPARENCY.md#what-operational-factors-and-settings-allow-for-effective-and-responsible-use-of-graphrag)

## Trademarks

This project may contain trademarks or logos for projects, products, or services. Authorized use of Microsoft
trademarks or logos is subject to and must follow
[Microsoft's Trademark &amp; Brand Guidelines](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Use of Microsoft trademarks or logos in modified versions of this project must not cause confusion or imply Microsoft sponsorship.
Any use of third-party trademarks or logos are subject to those third-party's policies.

## Privacy

[Microsoft Privacy Statement](https://privacy.microsoft.com/en-us/privacystatement)
