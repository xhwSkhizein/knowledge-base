"""Local originals and generated source reading pages; no fetching in CI."""
import hashlib
import html
import json
import re
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SOURCES = CONTENT / "sources"
MANIFEST = ROOT / "source-records/manifest.json"


def header(title, description):
    return "---\ntitle: " + json.dumps(title, ensure_ascii=False) + "\ndescription: " + json.dumps(description, ensure_ascii=False) + "\n---\n\n"


def read_manifest(urls):
    records = json.loads(MANIFEST.read_text())
    by_url, ids = {}, set()
    for r in records:
        url, ident = r['url'], r['id']
        if url in by_url or ident in ids or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', ident):
            raise ValueError(f"Duplicate or invalid archive ID: {ident}")
        if urlsplit(url).scheme != 'https' or urlsplit(url).username:
            raise ValueError(f"Invalid source URL: {ident}")
        ids.add(ident)
        by_url[url] = r
        if r['status'] == 'archived':
            for field in ('title','author','license','license_url','version','pinned_url','archived_on','notice','kind','archive_file','sha256','size'):
                if not r.get(field):
                    raise ValueError(f"Missing archive provenance: {ident}/{field}")
            if r['kind'] not in ('pdf','markdown','html') or r['archive_file'] != {'pdf':'original.pdf','markdown':'original.txt','html':'original.html.txt'}[r['kind']]:
                raise ValueError(f"Unexpected archive format: {ident}")
            p = SOURCES / ident / r['archive_file']
            raw = p.read_bytes()
            if hashlib.sha256(raw).hexdigest() != r['sha256'] or len(raw) != r['size']:
                raise ValueError(f"Changed original: {ident}; archive a new version instead")
            if r['kind'] == 'pdf' and not (raw.startswith(b'%PDF-') and b'%%EOF' in raw[-2048:]):
                raise ValueError(f"Invalid PDF: {ident}")
            if r['kind'] == 'markdown':
                raw.decode('utf-8')
                if not (p.parent / 'LICENSE.txt').is_file():
                    raise ValueError(f"Missing original license: {ident}")
        elif r['status'] != 'reference' or not r.get('reason'):
            raise ValueError(f"Missing archive or reference-only reason: {ident}")
    if set(by_url) != set(urls):
        raise ValueError(f"Explicitly register every cited URL; missing={set(urls)-set(by_url)}, uncited={set(by_url)-set(urls)}")
    assets_path = ROOT / "source-records/assets.json"
    if assets_path.exists():
        for item in json.loads(assets_path.read_text()):
            owner = item["source_id"]
            path = ROOT / item["destination"]
            if owner not in ids or not path.resolve().is_relative_to((SOURCES/owner/'assets').resolve()):
                raise ValueError(f"Invalid image archive: {item['destination']}")
            if not item.get("license_url") or not item.get("pinned_url") or item['mime'] not in ('image/png','image/jpeg','image/webp','image/gif'):
                raise ValueError(f"Missing image rights or unsupported format: {path}")
            data = path.read_bytes()
            if hashlib.sha256(data).hexdigest() != item['sha256'] or len(data) != item['size']:
                raise ValueError(f"Image hash mismatch: {path}")
    return by_url


def reading_copy(text, pinned_url):
    """Render Markdown prose locally, never execute upstream raw HTML or load embedded media.

    The untouched UTF-8 original remains separately available with its checksum.
    Relative links point to the pinned upstream location, not the local wiki.
    """
    if text.startswith('---\n') and '\n---\n' in text[4:]:
        text = text.split('---\n',2)[2]
    output, fence = [], None
    def target(s):
        if s.startswith('#'):
            return s
        resolved = urljoin(pinned_url, s)
        parsed = urlsplit(resolved)
        return resolved if parsed.scheme in ('https','http','mailto') and not parsed.username else '#'
    for line in text.splitlines():
        opening = re.match(r'^\s*(`{3,}|~{3,})',line)
        if opening:
            f = opening[1]
            if fence is None:
                # No user-defined attributes on fences.
                fence = f
                lang = line[opening.end():].strip()
                output.append(f + (lang if re.fullmatch(r'[\w+-]*',lang) else 'text'))
            elif f[0] == fence[0] and len(f) >= len(fence) and not line[opening.end():].strip():
                output.append(fence)
                fence = None
            else:
                output.append(line)
            continue
        if fence is not None:
            output.append(line)
            continue
        # Image references (including HTML img) become text links. No active HTML.
        line = re.sub(r'!\[', '[', line)
        line = re.sub(r'\]\(([^\s)<>]+)(?=[\s)])', lambda m: '](' + target(m[1]), line)
        line = re.sub(r'^(\s*\[[^\]]+\]:\s+)(\S+)',lambda m: m[1]+target(m[2]),line)
        line = html.escape(line, quote=False)
        output.append(line)
    if fence is not None:
        output.append(fence)
    return '\n'.join(output) + '\n'


def generate_sources(records, citations):
    output = {}
    archived = sum(r['status']=='archived' for r in records.values())
    index = header('原始资料库', '原文、出处、许可、版本与关联知识笔记')
    index += f'**{len(records)} 个来源 · {archived} 份原文存档 · {len(records)-archived} 个仅登记来源**\n\n'
    index += '原始资料独立于主题笔记。已归档资料可直接从本站读取，不依赖原站；仅登记资料没有被冒充为原文。\n\n[返回知识索引](../index.md)\n\n'
    for state, heading in [('archived','已归档原文'),('reference','仅登记来源：转载许可待核实或不允许公开全文')]:
        index += f'## {heading}\n\n'
        for url,r in sorted(records.items(), key=lambda kv:kv[1]['title'].casefold()):
            if r['status'] != state: continue
            ident = r['id']
            topics = citations[url]
            brief = ' · '.join(m['title'] for _,m in topics)
            index += f"- [{r['title']}]({ident}/index.md) · {brief}\n"
            page = header(r['title'], '原始资料存档' if state=='archived' else '仅登记原始出处 · 未存档全文')
            page += '[原始资料目录](../index.md)\n\n'
            page += f"- 原始链接：[访问原站]({url})\n"
            if r.get('source_type','').startswith('x-') or r.get('source_type')=='mirror':
                page += f"- 作者：{r['author']} (@{r['author_handle']})\n- 发布日期：{r['published_date']}（北京时间）\n- [X 原帖]({r['original_url']})\n"
            if state == 'archived':
                file = r['archive_file']
                page += f"- **[直接阅读完整原文（{'PDF' if r['kind']=='pdf' else ('HTML 原件' if r['kind']=='html' else 'Markdown 文本')}）]({file})** · {r['size']:,} 字节\n"
                page += f"- 作者/贡献者：{r['author']}\n- 固定版本：[原始版本]({r['pinned_url']}) · `{r['version']}`\n- 许可：[{r['license']}]({r['license_url']})\n- 归档日期：{r['archived_on']}\n- SHA-256：`{r['sha256']}`\n- 完整度：{r['notice']}\n"
                if r.get('license_evidence'): page += f"- [许可核验记录]({r['license_evidence']})\n"
                if (SOURCES / ident / 'LICENSE.txt').exists(): page += '- [原仓库完整许可证](LICENSE.txt)\n'
                if (SOURCES / ident / 'NOTICE.txt').exists(): page += '- [原仓库 NOTICE](NOTICE.txt)\n'
            else:
                page += f"- **状态：仅登记，原文未保存**\n- 原因：{r['reason']}\n"
                if r.get('license'): page += f"- 已查许可：{r['license']}\n"
            page += '\n## 摘要与关联知识\n\n'
            for p,m in topics:
                page += f"- [{m['title']}](../../{p.parent.name}/{p.name})：{m['description']}\n"
            if state=='archived' and r['kind']=='markdown':
                page += '\n## 原文阅读版\n\n以下是归档 Markdown 的站内阅读版；正文未总结或重写。链接显示与 HTML、媒体、MDN 模板的渲染可能不同。精确原件见上方链接。\n\n'
                page += reading_copy((SOURCES/ident/r['archive_file']).read_text(),r['pinned_url'])
            output[SOURCES/ident/'index.md'] = page
        index += '\n'
    output[SOURCES/'index.md'] = index
    return output
