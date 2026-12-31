# 知识花园 · Knowledge Base

面向 AI、软件工程和交互式学习的长期技术知识库。以 Markdown 作为唯一的知识数据源，每次更新后自动构建 GitHub Pages 网站。

- [在线阅读](https://wiki.o-ai.tech/)
- [知识索引](content/index.md)
- [更新记录](content/log.md)
- [原始资料库（全文归档、来源与版本）](content/sources/index.md)
- [来源登记](source-records/index.md)
- [Agent 维护规范](AGENTS.md)
- [知识库方法与工具选型](content/methods/llm-wiki.md)

## 维护

任何设备均可使用 Git 克隆此仓库；用任意 Markdown 编辑器修改 `content/` 内的文档。也可以将 `content/` 打开为 Obsidian vault。

```sh
git clone https://github.com/xhwSkhizein/knowledge-base.git
cd knowledge-base
python3 scripts/wiki.py sync
python3 scripts/wiki.py check
```

`content/sources/` 保存经许可的原文（PDF/原始 Markdown 文本）、许可证和阅读页；主题笔记保留独立的知识摘要。`source-records/manifest.json` 登记出处、版本、许可和 SHA-256。未经转载许可的资料明确标为仅登记。

`sync` 根据元数据更新分类索引、来源登记和原文阅读页；`check` 验证元数据、索引及站内链接、一部分常见凭据/私有地址泄漏。发布前仍需人或 Agent 逐条审视内容，机器检查不能证明不存在私人信息或事实错误。

阅读站以独立的静态生成器为入口（`scripts/build_site.py`）；无数据库或后端服务，保留稳定文章 URL、原始资料、分类、标签、搜索及关联阅读。

本地预览：`uv venv .site-venv && uv pip install -p .site-venv/bin/python -r requirements-site.txt`，随后运行 `.site-venv/bin/python scripts/build_site.py`、`.site-venv/bin/python scripts/check_site.py public` 和 `python3 -m http.server 8080 --directory public`。

提交到 main 后由 GitHub Actions 自动发布。不要直接编辑生成的索引，不要提交私人对话、内部数据或任何访问凭据。
