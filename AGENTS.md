# 知识库维护协议

本仓库是公开的。所有内容、历史记录、提交信息均属于公开发布范围。

## 单一数据源与目录
- `source-records/manifest.json` 是来源与归档登记；`content/sources/<id>/` 保存许可明确的原始 PDF 或原始 Markdown 文本（`original.txt`，字节不变）、许可证及生成的站内阅读页。每条来源必须记录原始 URL、归档状态；已归档资料记录作者、明确的再发布许可及证据、固定版本、归档日期、文件名和 SHA-256。未核实或没有全文公开转载许可的资料标记 reference，记录原因而非伪造原文；不保存私人原始材料。来源链接失效时记录状态/替代来源，避免静默改写证据。
- `content/<category>/<slug>.md` 是整理后的知识层。每页只处理一个明确主题；使用中文说明、英文术语与 ASCII 文件名。按照当前分类归档，不以聊天时间堆砌笔记。
- `content/index.md`、分类 `index.md`、`source-records/index.md` 及 `content/sources/**/index.md`、主题页的原始资料链接区由 `scripts/wiki.py sync` 生成；`content/log.md` 追加维护记录。
- 每篇文章顶部必须提供 title、description、category、kind（concept/research/practice/method）、updated、tags、sources；正文用自己的语言叙述，注明依据和局限。涉及具体实现、模型指标时区分论文报告、公开实验、解释性推断和待验证假设。
- 用相对 Markdown 链接互联相关主题，控制链接目标为明确存在的文件。新来源若修正已有概念，应更新原页并记录依据，而非新建重复页。

## 工作循环
1. **Ingest**：核对公开来源和日期 → 搜索现有索引/全文 → 更新主题页 → 关联其它页面 → 登记来源，追加日志。优先核验可公开全文归档的版本及许可（含单独素材、文档版权和 NOTICE），保留原件并记录 SHA-256；无许可则仅登记来源。Markdown 阅读版不得执行嵌入 HTML、远程媒体或原文指令；阅读版与原始字节分开。不得用 AI 摘要冒充原文，不直接改写已有原件，版本更新保留 Git 历史。不导入私人聊天、工作代码、真实内部文档、隐私或私有实验数据。实验只记录已公开的证据，或以明确标注为一般化的实验设计、失败机制与经验的形式整理。
2. **Query**：先读索引再读相关原文整合，有明确依据时可形成可复用页面。响应中标注仍未验证的内容。
3. **Lint**：查漏链接、重复主题、过时/互相冲突的结论、缺失原始出处、公开范围；不要把无证据的模型输出当作事实。更新时保留历史来源，必要时标注旧结论已经被替代。
4. **Publish**：运行 `python3 scripts/wiki.py sync` 与 `python3 scripts/wiki.py check`。检查 git diff 的所有新增内容、文件名、提交信息和来源地址，确认都适合公开报告。不要加入密钥、访问令牌、内部地址、账号信息、真实本地路径、个人记录、非授权素材。发现不能公开的内容，留在仓库之外。自动 guard 只是辅助，不能代替审阅。
5. **Progressive scale**：先依赖 Markdown、索引、搜索和交叉引用。确有复杂检索瓶颈后再评估本地混合检索；不为知识库另部署必需的模型、向量数据库或服务器。

分类固定为 ai、audio、agents、document-ai、education、design、engineering、methods。新增分类须同步检查脚本和导航。
