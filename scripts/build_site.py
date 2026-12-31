#!/usr/bin/env python3
"""Build a quiet, local-first reading site from the existing Markdown and archive manifests."""
from __future__ import annotations
import argparse
import html
import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit

import bleach
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from mdit_py_plugins.footnote import footnote_plugin

from wiki import CATEGORIES, CONTENT, ROOT, frontmatter, topics
from archives import read_manifest

E = lambda s: html.escape(str(s), quote=True)
MD = MarkdownIt('commonmark', {'html': True, 'linkify': False, 'breaks': False}).enable('table').enable('strikethrough').use(footnote_plugin)
ALLOWED = set('a p div span article section h1 h2 h3 h4 h5 h6 ul ol li dl dt dd table thead tbody tfoot tr th td caption blockquote pre code em strong b i s del ins sub sup mark br hr img figure figcaption details summary kbd samp var abbr address cite'.split())
ASSETS = json.loads((ROOT/'source-records/assets.json').read_text()) if (ROOT/'source-records/assets.json').exists() else []
MEDIA = defaultdict(dict)
for a in ASSETS:
    for key in {a['original_src'],a.get('source_path'),a.get('pinned_url'),a.get('download_url')} - {None}:
        MEDIA[a['source_id']][key.lstrip('./')] = '/' + a['destination'].removeprefix('content/')


def route(p: Path):
    rel=p.relative_to(CONTENT).as_posix()
    return '/' + (rel[:-8] if rel.endswith('index.md') else rel[:-3]+'/')


def slug(text):
    return re.sub(r'[^\w\u4e00-\u9fff-]+','-',text.casefold()).strip('-') or 'section'


def source_route(r): return '/sources/'+r['id']+'/'


def anchor(label, href, cls=''):
    return f'<a href="{E(href)}"'+(f' class="{E(cls)}"' if cls else '')+f'>{E(label)}</a>'


def link_local(url,p):
    q=urlsplit(url)
    if q.scheme:
        return url if q.scheme in ('https','http','mailto') and not q.username else None
    if url.startswith('#'):return url
    if q.netloc:return None
    target=(p.parent/unquote(q.path)).resolve()
    if target.is_relative_to(CONTENT) and target.exists():
        rel=route(target) if target.suffix=='.md' else '/'+target.relative_to(CONTENT).as_posix()
        return rel+('#'+q.fragment if q.fragment else '')
    return None


def sanitize(content, p=None, record=None):
    """Safe display copy, not a substitute for the byte-identical original.
    No active upstream scripts/iframes, remote images, badge beacons, or styles.
    """
    soup=BeautifulSoup(content,'html.parser')
    for el in soup.find_all(['script','style','iframe','object','embed','form','input','button','link','meta','noscript','svg','video','audio','source']):el.decompose()
    if record:
        # Badges and navigation tables at the top of README are not substantive text.
        for el in list(soup.find_all('img')):
            if not el.parent:continue
            original=el.get('src',''); alt=el.get('alt','')
            mapped=MEDIA[record['id']].get(original.lstrip('./'))
            if not mapped:
                mapped=MEDIA[record['id']].get(urljoin(record['pinned_url'],original).lstrip('./'))
            if mapped:
                el.attrs={'src':mapped,'alt':alt or '原文插图','loading':'lazy','decoding':'async'}
            else:
                low=(original+' '+alt).casefold()
                badge=any(t in low for t in ('shields.io','badge','github.com/actions','visitor','hits.','star-history','avatar','license','w3c-logo','w3c-icon','logo','img.shields','contrib.rocks','/team/','sponsor:','partner:','qr code','qr-code','wechat','product hunt','producthunt','img.youtube.com','social-preview','try-in-browser.svg','download-app.svg'))
                if badge:
                    if el.parent.name=='a' and not el.parent.get_text(strip=True):el.parent.decompose()
                    else:el.decompose()
                else:
                    text=soup.new_tag('span');text['class']='missing-figure';text.string='［插图未归档'+('：'+alt if alt else '')+'］';el.replace_with(text)
        # README picture wrappers and non-actionable empty links are removed, not loaded.
        for el in list(soup.find_all(['picture','center','font'])):el.unwrap()
    for a in list(soup.find_all('a')):
        if not a.parent:continue
        href=a.get('href','')
        if not href:
            a.unwrap();continue
        if record:
            if href.startswith('#'):new=href
            elif href.startswith('/sources/'):new=href
            else:
                new=urljoin(record['pinned_url'],href)
                u=urlsplit(new)
                if u.scheme not in ('http','https','mailto') or u.username:new=None
                if new and u.hostname in ('localhost','127.0.0.1'):new=None
        else:new=link_local(href,p)
        if not new:a.unwrap();continue
        a.attrs={'href':new}
        if urlsplit(new).scheme in ('https','http'):
            a['rel']='noopener noreferrer';a['class']='external'
        if record and a.find('img') and not a.get_text(strip=True):a.unwrap()
    for el in soup.find_all('img'):
        if not record:
            new=link_local(el.get('src',''),p)
            if not new or not new.startswith('/'):
                el.replace_with(soup.new_string('［外部图片未归档］'));continue
            el.attrs={'src':new,'alt':el.get('alt',''),'loading':'lazy','decoding':'async'}
    seen=Counter();toc=[]
    for el in soup.find_all(['h1','h2','h3','h4','h5','h6']):
        text=el.get_text(' ',strip=True)
        if not text:continue
        existing=el.get('id'); ident=existing or slug(text);seen[ident]+=1
        if seen[ident]>1:ident+=f'-{seen[ident]}'
        el['id']=ident
        if el.name=='h1':el.name='h2'
        if el.name in ('h2','h3') and len(toc)<80:toc.append((el.name,ident,text))
    if record:
        # Keep an upstream table of contents available, but don't repeat it as a long first-screen list.
        if record['kind']=='markdown':
            for heading in list(soup.find_all(['h2','h3','h4'])):
                title=heading.get_text(' ',strip=True).casefold()
                if title in {'contents','table of contents','目录','content'}:
                    sibling=heading.find_next_sibling()
                    if sibling and sibling.name in ('ul','ol') and sibling.find('a'):
                        detail=soup.new_tag('details'); summary=soup.new_tag('summary'); summary.string='原文目录'; detail.append(summary)
                        heading.insert_before(detail); detail.append(sibling.extract()); heading.decompose()
            for el in reversed(list(soup.find_all(['p','div','section','span']))):
                if el.parent and not el.get_text(strip=True) and not el.find(['img','table','pre','hr','details']):el.decompose()
        # No upstream class or ID can collide with the application's own controls.
        ids={}
        for el in soup.find_all(id=True):
            old=el['id']; ids[old]='ref-'+old; el['id']=ids[old]
        for el in soup.find_all(class_=True):
            keep=[c for c in el.get('class',[]) if c in ('missing-figure','external') or c.startswith('language-') and el.name=='code']
            if keep:el['class']=keep
            else:del el['class']
        for a in soup.select('a[href^="#"]'):
            fragment=unquote(a['href'][1:]); a['href']='#'+ids[fragment] if fragment in ids else record['pinned_url']+a['href']
        toc=[(level,ids.get(ident,ident),title) for level,ident,title in toc if ident in ids]
    for el in soup.find_all('table'):
        wrap=soup.new_tag('div');wrap['class']='table-wrap';el.wrap(wrap)
    cleaned=bleach.clean(str(soup),tags=ALLOWED,attributes={'*':['id','class','title'],'a':['href','rel'],'img':['src','alt','loading','decoding'],'ol':['start'],'th':['scope','colspan','rowspan'],'td':['colspan','rowspan'],'details':['open']},protocols=['http','https','mailto'],strip=True,strip_comments=True)
    return cleaned,toc


def raw_reader(r):
    p=CONTENT/'sources'/r['id']/r['archive_file']; raw=p.read_text()
    if r['kind']=='html':
        soup=BeautifulSoup(raw,'html.parser'); document=soup.body or soup
        return sanitize(str(document),record=r)
    if raw.startswith('---\n') and '\n---\n' in raw[4:]:raw=raw.split('---\n',2)[2]
    return sanitize(MD.render(raw),record=r)


def status(r):
    return '<span class="status saved">已存原文</span>' if r['status']=='archived' else '<span class="status waiting">仅登记</span>'


def count_sources(rows):
    n=sum(r['status']=='archived' for r in rows)
    return f'{n} 份关联原件' if n else '仅来源登记'


def shell(title, desc, main, current='/', aside='', wide=False):
    nav=[('/','知识首页'),('/sources/','原始资料'),('/tags/','标签')]
    top=''.join(anchor(label,url,'nav-active' if current==url or url!='/' and current.startswith(url) else '') for url,label in nav)
    cats=''.join(anchor(label,'/'+k+'/', 'cat-current' if current.startswith('/'+k+'/') else '') for k,label in CATEGORIES.items())
    toc=aside if aside else ''
    attrs='layout wide' if wide else 'layout'
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)} · 知识花园</title><meta name="description" content="{E(desc)}"><link rel="stylesheet" href="/static/reader.css"><script src="/static/theme.js"></script></head><body>
<a class="skip" href="#main">跳到正文</a><header class="topbar"><div class="topinner"><a href="/" class="brand"><span class="brand-mark" aria-hidden="true"><i></i><i></i><i></i></span>知识花园<span class="brand-en"> / KNOWLEDGE GARDEN</span></a><nav class="topnav" aria-label="主导航">{top}</nav><div class="top-actions"><button class="search-trigger" type="button" aria-label="搜索全站"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 4 4"/></svg><span>搜索</span><kbd>⌘ K</kbd></button><button type="button" id="theme-toggle" class="icon-btn" aria-label="切换明暗主题"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.9 13.3A9 9 0 0 1 10.7 3.1 9 9 0 1 0 20.9 13.3Z"/></svg></button></div></div></header>
<div class="{attrs}"><aside class="sidenav" aria-label="领域导航"><div class="side-label">探索知识</div><nav>{cats}</nav><div class="side-links">{anchor('原始资料库','/sources/','cat-current' if current.startswith('/sources/') else '')}{anchor('更新记录','/log/')}</div><div class="side-note">原始资料与知识笔记分别维护。<br>{anchor('在 GitHub 查看仓库','https://github.com/xhwSkhizein/knowledge-base')}</div></aside><main id="main" tabindex="-1">{main}</main>{('<aside class="righttoc">'+toc+'</aside>') if toc else ''}</div>
<footer class="footer"><span>知识花园 · 持续整理，保留出处</span><a href="https://github.com/xhwSkhizein/knowledge-base">GitHub</a></footer>
<dialog id="search-dialog" aria-label="搜索知识"><div class="search-box"><label for="search-input">搜索知识与原文</label><button id="close-search" aria-label="关闭搜索" type="button">关闭</button><input type="search" id="search-input" autocomplete="off" placeholder="输入主题、模型名或关键词…"></div><div id="search-status" role="status" class="search-status"></div><div id="search-results" class="search-results"></div></dialog><script defer src="/static/reader.js"></script></body></html>'''


def breadcrumb(*pairs):
    return '<nav class="crumb" aria-label="当前位置">'+'<span aria-hidden="true">/</span>'.join(anchor(label,url) for label,url in pairs)+'</nav>'


def row(title,desc,url,meta='',marker=''):
    return f'<li class="result-row"><div class="row-main">{anchor(title,url,"row-title")}<p>{E(desc)}</p></div><div class="row-meta">{marker}<span>{E(meta)}</span></div></li>'


def toc_markup(toc):
    if len(toc)<2:return ''
    return '<div class="side-label">本页内容</div><nav aria-label="文章目录">'+''.join(anchor(t[2],'#'+quote(t[1]),'toc-sub' if t[0]=='h3' else '') for t in toc)+'</nav>'


def source_card(r):
    return f'<li class="source-row"><div><a href="{source_route(r)}">{E(r["title"])}</a><p>{E(r.get("author","原始出处"))}</p></div>{status(r)}</li>'


def build(out):
    groups=topics(); allnotes=[(p,m) for items in groups.values() for p,m in items]; urls={u for _,m in allnotes for u in m['sources']}; records=read_manifest(urls)
    citations=defaultdict(list)
    for p,m in allnotes:
        for u in m['sources']:citations[u].append((p,m))
    if out.exists():
        if any(out.iterdir()) and not (out/'.wiki-site-build').is_file(): raise ValueError('Refusing to remove a non-site output directory')
        shutil.rmtree(out)
    out.mkdir(parents=True);(out/'.wiki-site-build').write_text('');(out/'.nojekyll').write_text('');shutil.copytree(ROOT/'site',out/'static')
    search=[]
    def write(url,title,desc,body,aside='',wide=False):
        dst=out/url.strip('/')/'index.html';dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(shell(title,desc,body,url,aside,wide))
    archived=sum(r['status']=='archived' for r in records.values())
    # Home: a direct choice between finding a topic and reading actual evidence.
    hero=f'<section class="hero"><div class="kicker">个人技术知识库</div><h1>从原文出发，<br>积累自己的知识。</h1><p>AI、工程、语音与交互设计的长期阅读记录。<br class="desktop-br">先读原文，再形成自己的理解。</p><div class="hero-actions">{anchor("浏览原始资料 →","/sources/","primary")}{anchor("按领域探索","#topics","secondary")}</div><div class="hero-stats"><span><strong>{len(allnotes)}</strong> 篇主题笔记</span><span><strong>{archived}</strong> 份原文存档</span><span><strong>{len(CATEGORIES)}</strong> 个领域</span></div></section>'
    featured=['design/interactive-visual-essays','ai/parattt','agents/context-management']
    by_slug={p.relative_to(CONTENT).with_suffix('').as_posix():(p,m) for p,m in allnotes}
    recent=''.join(row(m['title'],m['description'],route(p),CATEGORIES[m['category']],count_sources([records[u] for u in m['sources']])) for p,m in [by_slug[x] for x in featured if x in by_slug])
    cats=''.join(f'<a class="category" href="/{k}/"><span><strong>{E(title)}</strong><small>{len(groups[k])} 篇笔记</small></span><span aria-hidden="true">↗</span></a>' for k,title in CATEGORIES.items())
    home=hero+'<section class="home-section"><div class="section-heading"><h2>精选主题</h2><span>从这里开始</span></div><ul class="result-list">'+recent+'</ul></section><section class="home-section" id="topics"><div class="section-heading"><h2>按领域浏览</h2><span>持续更新</span></div><div class="categories">'+cats+'</div></section>'
    write('/','首页','长期技术阅读及原件归档',home,wide=True)
    for k,title in CATEGORIES.items():
        items=groups[k]; listing=''.join(row(m['title'],m['description'],route(p),count_sources([records[u] for u in m['sources']])) for p,m in items)
        write('/'+k+'/',title,title,breadcrumb(('首页','/'))+f'<div class="page-intro"><span class="kicker">主题分类 · {len(items)} 篇</span><h1>{E(title)}</h1><p>主题笔记及关联的原始研究、技术文档和实践。</p></div><ul class="result-list">{listing}</ul>',wide=True)
    # Sources: archived originals are the default list, unarchived evidence has a separate tab.
    for state in ('archived','reference'):
        selected=[r for r in records.values() if r['status']==state]; current='/sources/' if state=='archived' else '/sources/references/'
        intro=breadcrumb(('首页','/'))+f'<div class="page-intro"><span class="kicker">原始资料 · {len(records)} 个来源</span><h1>原始资料库</h1><p>原件保存在 GitHub，许可、版本与出处随资料一起保留。</p></div><div class="source-tabs">{anchor(f"已归档原文 {archived}","/sources/","selected" if state=="archived" else "")}{anchor(f"仅登记 {len(records)-archived}","/sources/references/","selected" if state=="reference" else "")}{anchor("X 文章","/sources/x/")}</div>'
        if state=='reference':intro+='<div class="quiet-callout">这些资料尚无明确的公开全文转载许可，或原站许可限制再发布。它们有来源记录与独立笔记，但不属于本地原文存档。</div>'
        grouping=defaultdict(list)
        for r in selected:grouping[citations[r['url']][0][1]['category']].append(r)
        for k in CATEGORIES:
            if not grouping[k]:continue
            intro+=f'<section class="source-group"><div class="section-heading"><h2>{E(CATEGORIES[k])}</h2><span>{len(grouping[k])} 份</span></div><ul class="result-list">'
            for r in sorted(grouping[k],key=lambda r:r['title'].casefold()):
                desc=' · '.join(m['title'] for _,m in citations[r['url']])
                meta=('PDF' if r.get('kind')=='pdf' else ('HTML' if r.get('kind')=='html' else '文档')) if state=='archived' else '原站'
                intro+=row(r['title'],desc,source_route(r),meta)
            intro+='</ul></section>'
        write(current,'原始资料库','完整原件与出处',intro,wide=True)
    # X articles are easy to find, but a reference record is never presented as an archived original.
    x_records=[r for r in records.values() if r.get('source_type','').startswith('x-')]
    xlist=breadcrumb(('首页','/'),('原始资料','/sources/'))+'<div class="page-intro"><span class="kicker">X · '+str(len(x_records))+' 个原始出处</span><h1>X 文章与讨论</h1><p>按作者、日期查看原始文章。未有公开转载许可的全文不保存在本站。</p></div><div class="source-tabs">'+anchor('已归档原文','/sources/')+anchor('仅登记','/sources/references/')+anchor('X 文章','/sources/x/','selected')+'</div><ul class="result-list">'
    for r in sorted(x_records,key=lambda r:r.get('published_at',''),reverse=True):
        xlist+=row(r['title'],r['author']+' @'+r['author_handle']+' · '+r['published_date'],source_route(r),'X 原帖')
    write('/sources/x/','X 文章与讨论','作者、发布时间与原始出处',xlist+'</ul>',wide=True)
    # Note reading: no technical metadata before the text; evidence surfaced as a compact entry.
    for p,m in allnotes:
        _,original=frontmatter(p); body=re.split(r'\n## 公开来源\b|\n<!-- SOURCE-ARCHIVE:START -->',original,maxsplit=1)[0]
        # Chinese word boundaries: strip standardized reference and related sections from main prose.
        body=body.split('\n## 公开来源')[0].split('\n## 相关主题')[0]
        article,toc=sanitize(MD.render(body),p=p)
        rr=[records[u] for u in m['sources']]; n=sum(r['status']=='archived' for r in rr)
        main=breadcrumb(('首页','/'),(CATEGORIES[m['category']],'/'+m['category']+'/'))+f'<div class="reading-header"><span class="kicker">知识笔记 · {E(m["updated"])}</span><h1>{E(m["title"])}</h1><p class="dek">{E(m["description"])}</p><div class="tags">'+''.join(anchor(t,'/tags/'+quote(t)+'/') for t in m['tags'])+'</div></div>'
        x=[r for r in rr if r.get('source_type','').startswith('x-')]
        if x:
            main+='<div class="article-attribution"><strong>文章来源</strong>'+''.join('<span>'+E(r['author'])+' @'+E(r['author_handle'])+' · '+E(r['published_date'])+' · '+anchor('X 原帖 ↗',r['original_url'])+'</span>' for r in x)+'<small>本页为独立整理的知识笔记，不是原文转载。</small></div>'
        main+=f'<div class="evidence-entry"><span><strong>关联原始资料</strong> · {n} 份已存档 / {len(rr)} 个来源</span>{anchor("查看原文 ↓","#evidence","text-action")}</div><article class="prose">{article}</article><section id="evidence" class="evidence-section"><div class="section-heading"><h2>原始资料与出处</h2><span>{len(rr)} 个来源</span></div><ul class="sources-list">'+''.join(source_card(r) for r in rr)+'</ul></section>'
        related=[]
        for other,om in allnotes:
            if other==p:continue
            same=set(m['sources'])&set(om['sources']); tag=set(m['tags'])&set(om['tags']); linked= other.name in original or p.name in frontmatter(other)[1]
            if same or linked or tag:related.append((4*len(same)+3*linked+len(tag),other,om))
        if related:
            related=sorted(related,key=lambda x:(-x[0],x[1].name))[:5]
            main+='<section class="evidence-section"><h2>继续阅读</h2><ul class="result-list">'+''.join(row(om['title'],om['description'],route(op),CATEGORIES[om['category']]) for _,op,om in related)+'</ul></section>'
        write(route(p),m['title'],m['description'],main,toc_markup(toc))
        search.append({'title':m['title'],'description':m['description'],'path':route(p),'type':'知识笔记','category':CATEGORIES[m['category']],'text':BeautifulSoup(article,'html.parser').get_text(' ',strip=True)[:5000],'tags':m['tags']})
    # Sources: actual content above metadata; only reference records use the original external page as primary destination.
    for r in records.values():
        current=source_route(r); saved=r['status']=='archived'; content=''; toc=[]
        top=breadcrumb(('首页','/'),('原始资料','/sources/'))+f'<div class="reading-header source-header">{status(r)}<h1>{E(r["title"])}</h1><p class="dek">{E(r.get("author","外部来源"))}'+(' · '+E(r['archived_on'])+' 归档' if saved else '')+'</p></div>'
        if r.get('source_type','').startswith('x-') or r.get('source_type')=='mirror':
            top+='<div class="article-attribution"><strong>来源</strong><span>'+E(r['author'])+' @'+E(r['author_handle'])+' · '+E(r['published_date'])+'（北京时间）</span><span>'+anchor('X 原帖 ↗',r['original_url'])+'</span></div>'
            if r.get('access_note'):top+='<p class="subtle">'+E(r['access_note'])+'</p>'
        if saved:
            file=current+r['archive_file']; n_assets=sum(a['source_id']==r['id'] for a in ASSETS)
            if r['kind']=='pdf':
                top+=f'<div class="source-actions">{anchor("打开完整 PDF 原文 ↗",file,"primary")}{anchor("原始出处 ↗",r["url"],"subtle-link")}</div><div class="pdf-frame"><iframe title="论文 PDF 原文" src="{E(file)}" loading="lazy"></iframe><p>若浏览器未显示预览，{anchor("打开 PDF",file)}。</p></div>'
            else:
                content,toc=raw_reader(r)
                top+=f'<div class="source-actions">{anchor("下载 / 查看原始文件",file,"secondary")}{anchor("原始出处 ↗",r["url"],"subtle-link")}<span class="subtle">'+(f'{n_assets} 张本地图像' if n_assets else '原始文件已保存')+'</span></div>'
                top+='<article class="prose original">'+content+'</article>'
        else:
            top+=f'<div class="quiet-callout"><strong>原文尚未公开存档</strong><p>{E(r["reason"])}</p></div><div class="source-actions">{anchor("前往原站阅读 ↗",r["url"],"primary")}</div>'
        related=citations[r['url']]
        top+='<section class="evidence-section"><h2>相关知识笔记</h2><ul class="result-list">'+''.join(row(m['title'],m['description'],route(p),CATEGORIES[m['category']]) for p,m in related)+'</ul></section>'
        if saved:
            details=[('原始地址',anchor('访问原站',r['url'])),('固定版本',anchor(r['version'],r['pinned_url'])),('作者',E(r['author'])),('许可',anchor(r['license'],r['license_url'])),('完整度',E(r['notice'])),('校验 SHA-256',f'<code>{E(r["sha256"])}</code>')]
            if (CONTENT/'sources'/r['id']/'LICENSE.txt').exists():details.append(('许可原件',anchor('LICENSE',current+'LICENSE.txt')))
            if (CONTENT/'sources'/r['id']/'NOTICE.txt').exists():details.append(('NOTICE',anchor('原始 NOTICE',current+'NOTICE.txt')))
            if r.get('license_evidence'):details.append(('许可依据',anchor('官方记录',r['license_evidence'])))
            image_rows=[a for a in ASSETS if a['source_id']==r['id']]
            if image_rows:
                details.append(('归档图像','<ul>'+''.join('<li>'+anchor(Path(a['source_path']).name,'/'+a['destination'].removeprefix('content/'))+' · '+anchor('出处',a['pinned_url'])+'</li>' for a in image_rows)+'</ul>'))
            top+='<details class="provenance"><summary>版本、许可与完整归档信息</summary><dl>'+''.join(f'<dt>{E(k)}</dt><dd>{v}</dd>' for k,v in details)+'</dl></details>'
        write(current,r['title'],'原始资料' if saved else '原文尚未存档',top,toc_markup(toc))
        search.append({'title':r['title'],'description':' · '.join(m['title'] for _,m in related),'path':current,'type':'原始资料' if saved else '仅登记来源','category':CATEGORIES[related[0][1]['category']],'text':BeautifulSoup(content,'html.parser').get_text(' ',strip=True)[:4000],'tags':[]})
    # Tags and log keep old routes usable; copy raw files under identical paths.
    tags=defaultdict(list)
    for p,m in allnotes:
        for t in m['tags']:tags[t].append((p,m))
    write('/tags/','标签','主题标签','<div class="page-intro"><h1>标签</h1><p>从术语进入相关主题。</p></div><div class="tag-grid">'+''.join(anchor(f'{t} · {len(rows)}','/tags/'+quote(t)+'/') for t,rows in sorted(tags.items()))+'</div>',wide=True)
    for t,rows in tags.items():write('/tags/'+t+'/',t,'标签',breadcrumb(('标签','/tags/'))+f'<div class="page-intro"><h1>{E(t)}</h1></div><ul class="result-list">'+''.join(row(m['title'],m['description'],route(p),CATEGORIES[m['category']]) for p,m in rows)+'</ul>',wide=True)
    p=CONTENT/'log.md';m,body=frontmatter(p);article,toc=sanitize(MD.render(body),p=p);write('/log/','更新记录','更新记录','<div class="reading-header"><h1>更新记录</h1></div><article class="prose">'+article+'</article>',toc_markup(toc))
    for p in (CONTENT/'sources').rglob('*'):
        if p.is_file() and p.suffix!='.md':
            target=out/p.relative_to(CONTENT);target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
    (out/'static/search-index.json').write_text(json.dumps(search,ensure_ascii=False,separators=(',',':')))
    print(f'Built {len(allnotes)} notes, {len(records)} source pages, {len(ASSETS)} media files.')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'public');args=parser.parse_args();build(args.output.resolve())
