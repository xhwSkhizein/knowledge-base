---
title: "Quartz 5 官方文档首页"
description: "原始资料存档"
---

[原始资料目录](../index.md)

- 原始链接：[访问原站](https://quartz.jzhao.xyz/)
- **[直接阅读完整原文（Markdown 文本）](original.txt)** · 3,740 字节
- 作者/贡献者：Quartz contributors / Jacky Zhao
- 固定版本：[原始版本](https://github.com/jackyzha0/quartz/blob/260c208ebbb402fa1a70fb4122f9cc87ed943498/docs/index.md) · `260c208ebbb402fa1a70fb4122f9cc87ed943498`
- 许可：[MIT](https://github.com/jackyzha0/quartz/blob/260c208ebbb402fa1a70fb4122f9cc87ed943498/LICENSE.txt)
- 归档日期：2026-12-31
- SHA-256：`ca453f6c8dce4522278da7bbd0b678f9a687a002291fed0adf3e3efa904a3a2b`
- 完整度：Quartz 5 官方文档首页原 Markdown 完整保留。
- [原仓库完整许可证](LICENSE.txt)

## 摘要与关联知识

- [Karpathy 的 LLM Wiki：知识编译而不是重复问答](../../methods/llm-wiki.md)：分层 Markdown、增量维护、开源方案选型与发布

## 原文阅读版

以下是归档 Markdown 的站内阅读版；正文未总结或重写。链接显示与 HTML、媒体、MDN 模板的渲染可能不同。精确原件见上方链接。


Quartz is a fast, batteries-included static-site generator that transforms Markdown content into fully functional websites. Thousands of students, developers, and teachers are [[showcase|already using Quartz]] to publish personal notes, websites, and [digital gardens](https://jzhao.xyz/posts/networked-thought) to the web.

## 🪴 Get Started

Quartz requires **at least [Node](https://nodejs.org/) v22.22** and `npm` v10.9.2 to function correctly. Ensure you have these installed on your machine before continuing. See the [[getting-started/index#Prerequisites|prerequisites]] for help installing them.

&gt; [!tip] GitHub users
&gt; You can also use the **[GitHub template](https://github.com/jackyzha0/quartz/generate)** to create your repository in one click, then clone that instead. See [[installation#Option A Use the GitHub Template Recommended|Option A]] in the installation guide.

```shell
# 1. Clone the Quartz repository
git clone https://github.com/jackyzha0/quartz.git
cd quartz

# 2. Install dependencies
npm i

# 3. Initialize your site (choose a template, set your base URL, import content)
#    This also installs the plugins your template uses
npx quartz create

# 4. Preview your site locally
npx quartz build --serve
```

Your site is now running at `http://localhost:8080`. From here:

- **[[authoring-content|Write content]]** in the `content/` folder
- **[[installation|Push to GitHub]]** with `npx quartz sync`
- **[[hosting|Deploy]]** to GitHub Pages, Cloudflare, Netlify, or Vercel

&gt; [!tip] Notes on GitHub
&gt; If your notes are already in a GitHub repository, the [[github-action|Quartz GitHub Action]] publishes them to GitHub Pages without cloning Quartz.

For the full walkthrough, see the [[getting-started/index|Getting Started]] guide.

### Returning User?

Already have a Quartz repository and cloning it on a new machine?

```shell
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
npm ci
npx quartz plugin install
npx quartz build --serve
```

&gt; [!tip]
&gt; If you hit build errors on a fresh clone, try `npx quartz plugin install --latest` to refresh plugins to their latest versions. See [[troubleshooting#Plugins fail to build on a fresh clone]] for details.

## 🔧 Features

- [[Obsidian compatibility]], [[full-text search]], [[graph view]], [[wikilinks|wikilinks, transclusions]], [[plugins/Backlinks]], [[features/Latex|Latex]], [[syntax highlighting]], [[popover previews]], [[Docker Support]], [[i18n|internationalization]], [[features/comments|comments]] and [many more](https://github.com/jackyzha0/quartz/blob/260c208ebbb402fa1a70fb4122f9cc87ed943498/docs/features/) right out of the box
- Hot-reload on configuration edits and incremental rebuilds for content edits
- Simple JSX layouts and [[creating components|page components]]
- [[SPA Routing|Ridiculously fast page loads]] and tiny bundle sizes
- Fully-customizable parsing, filtering, and page generation through [[making plugins|plugins]]

For a comprehensive list of features, visit the [features page](https://github.com/jackyzha0/quartz/blob/260c208ebbb402fa1a70fb4122f9cc87ed943498/docs/features/). You can read more about the _why_ behind these features on the [[philosophy]] page and a technical overview on the [[architecture]] page.

### 🚧 Troubleshooting + Updating

Having trouble with Quartz? Try searching for your issue using the search feature or check the [[troubleshooting]] page. If you haven't already, [[upgrading|upgrade]] to the newest version of Quartz to see if this fixes your issue.

If you're still having trouble, feel free to [submit an issue](https://github.com/jackyzha0/quartz/issues) if you feel you found a bug (include the output of `npx quartz info`) or ask for help in our [Discord Community](https://discord.gg/cRFFHYye7t). You can also browse the [[community]] page for third-party plugins and resources.
