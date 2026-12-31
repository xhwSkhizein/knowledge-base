#!/usr/bin/env python3
"""Generate navigation and a source ledger; validate ordinary Markdown and public content."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
CATEGORIES = {
    "ai": "AI 架构与推理",
    "audio": "音频、语音与视频",
    "agents": "Agent 与上下文",
    "document-ai": "文档理解与 OCR",
    "education": "教育与学习",
    "design": "设计与交互",
    "engineering": "软件工程与实验方法",
    "methods": "知识管理",
}
KINDS = {"concept", "research", "practice", "method"}
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\s]+)\)")
# Signals only. A passing scan is not a privacy guarantee.
PRIVATE = [
    re.compile(r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b"),
    re.compile(r"https?://(?:localhost|127\.0\.0\.1)(?::\d+)?"),
    re.compile(r"/(?:Users|home)/[^/\s]+/"),
    re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{25,}|sk-[A-Za-z0-9_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"),
    re.compile(r"https?://chatgpt\.com/(?:c/|dots)"),
    re.compile(r"(?i)\b(?:api[_-]?key|password|secret|token)\s*[:=]\s*[\"`']?[A-Za-z0-9_./+=-]{24,}"),
]

def frontmatter(path):
    s = path.read_text()
    fields = s.split("---\n", 2)
    if len(fields) != 3 or fields[0]:
        raise ValueError("missing frontmatter")
    meta = {}
    for line in fields[1].splitlines():
        if not line.strip():
            continue
        key, sep, val = line.partition(": ")
        if not sep or key in meta:
            raise ValueError(f"invalid meta field: {line}")
        try:
            meta[key] = json.loads(val)
        except json.JSONDecodeError:
            meta[key] = val
    return meta, fields[2]

def header(title, desc):
    return f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\ndescription: {json.dumps(desc, ensure_ascii=False)}\n---\n"

def topics():
    groups = {k: [] for k in CATEGORIES}
    for p in sorted(CONTENT.glob("*/*.md")):
        if p.name == "index.md":
            continue
        meta, body = frontmatter(p)
        missing = {"title","description","category","kind","updated","tags","sources"} - meta.keys()
        if missing:
            raise ValueError(f"{p.relative_to(ROOT)} missing {missing}")
        if p.parent.name not in CATEGORIES or meta["category"] != p.parent.name or meta["kind"] not in KINDS:
            raise ValueError(f"invalid category or kind: {p}")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", p.stem):
            raise ValueError(f"invalid slug: {p}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(meta["updated"])):
            raise ValueError(f"invalid update: {p}")
        if not isinstance(meta["tags"], list) or not meta["tags"] or not all(isinstance(t,str) for t in meta["tags"]):
            raise ValueError(f"invalid tags: {p}")
        if not isinstance(meta["sources"], list) or not meta["sources"] or not all(isinstance(u,str) and urlsplit(u).scheme=="https" and urlsplit(u).netloc and not urlsplit(u).username for u in meta["sources"]):
            raise ValueError(f"no valid public sources: {p}")
        if not any(u in body for u in meta["sources"]):
            raise ValueError(f"no source cited in body: {p}")
        groups[p.parent.name].append((p,meta))
    return groups

def generated(groups):
    count = sum(len(v) for v in groups.values())
    home = header("知识花园", "把零散的技术阅读编译成可持续增长的知识")
    home += f"技术阅读、公开论文、开源实现与一般化实验经验。当前收录 **{count} 篇主题笔记**，按 {len(CATEGORIES)} 个领域组织。\n\n"
    home += "每篇笔记尽量回答：它解决什么问题、怎么实现、有哪些证据、适用边界在哪里。可通过搜索、标签、双向链接和分类持续探索。\n\n"
    out, records = {}, {}
    for k, title in CATEGORIES.items():
        items = sorted(groups[k],key=lambda x: (x[1]["updated"],x[0].name),reverse=True)
        home += f"## [{title}]({k}/index.md)（{len(items)}）\n\n"
        folder = header(title, f"{title}：知识主题目录")
        folder += "[返回知识索引](../index.md)\n\n"
        for p,m in items:
            home += f"- [{m['title']}]({k}/{p.name}) · {m['description']}\n"
            folder += f"- [{m['title']}]({p.name}) · {m['description']}\n"
            for u in m["sources"]:
                records.setdefault(u,[]).append((p,m))
        home += "\n"
        out[CONTENT/k/"index.md"] = folder
    home += "## 如何使用\n\n[知识库方法](methods/llm-wiki.md) · [更新记录](log.md) · [在 GitHub 修改](https://github.com/xhwSkhizein/knowledge-base)\n"
    out[CONTENT/"index.md"] = home
    ledger = "# 公开来源登记\n\n仅保存公开 URL 与引用关系，不复制文章全文。由主题页元数据生成；来源记录不证明目标永远可访问。\n\n"
    for i,(url,items) in enumerate(sorted(records.items()),1):
        ledger += f"{i}. [{url}]({url}) — " + "；".join(f"[{m['title']}](../content/{p.parent.name}/{p.name})" for p,m in items) + "\n"
    out[ROOT/"source-records/index.md"] = ledger
    return out

def validate_links(path):
    s = path.read_text()
    errors = []
    for match in LINK.finditer(s):
        url = match[1]
        parts = urlsplit(url)
        if parts.scheme or not parts.path:
            continue
        target = (path.parent / unquote(parts.path)).resolve()
        if not target.is_relative_to(ROOT) or not target.exists():
            errors.append(f"broken link {path.relative_to(ROOT)} -> {url}")
    for r in PRIVATE:
        if r.search(s):
            errors.append(f"potential private information: {path.relative_to(ROOT)}")
    return errors

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command",choices=("sync","check"))
    args = parser.parse_args()
    groups = topics()
    output = generated(groups)
    if args.command == "sync":
        for p,s in output.items():
            p.write_text(s)
    errors = [f"stale generated file: {p.relative_to(ROOT)}" for p,s in output.items() if not p.exists() or p.read_text()!=s]
    for p in [*CONTENT.rglob("*.md"), *list((ROOT/"source-records").rglob("*.md")),ROOT/"README.md",ROOT/"AGENTS.md"]:
        errors.extend(validate_links(p))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"OK: {sum(len(v) for v in groups.values())} notes, {len(output)} generated indexes, local links + disclosure guard passed")

if __name__ == "__main__":
    main()
