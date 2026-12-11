#!/usr/bin/env python3
"""把产品仓库渲染成 GitHub Pages 静态站点（GitHub README 风格）。

    python3 tools/build_site.py            # 在仓库根目录运行，输出到 _site/

输入（仓库内）:
    README.md               → _site/index.html
    documents/*.md          → _site/pages/<slug>.html
    documents/index.json    页面导航与版本信息（由工作区 tools/fetch_feishu.py 生成）
    site/site.json          站点配置（产品名、侧栏链接等）
    site/style.css
依赖: pip install markdown-it-py mdit-py-plugins
"""
import html, json, os, re, shutil, sys
from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
OUT = os.path.join(ROOT, "_site")
CFG = json.load(open(os.path.join(ROOT, "site", "site.json")))
INDEX = json.load(open(os.path.join(ROOT, "documents", "index.json")))


def slugify(s):
    s = re.sub(r"<[^>]+>", "", s).strip().lower()
    s = re.sub(r"[^\w一-鿿\- ]", "", s)
    return re.sub(r"\s", "-", s)      # 与 GitHub 一致：每个空格各变一个 -（"A & B" → a--b）


md = (MarkdownIt("commonmark", {"html": True, "linkify": False, "typographer": False})
      .enable(["table", "strikethrough"])
      .use(anchors_plugin, min_level=1, max_level=4, slug_func=slugify, permalink=False))


def toc_of(body):
    items = re.findall(r'<h([23]) id="([^"]+)">(.*?)</h\1>', body)
    return [(int(l), i, html.unescape(re.sub(r"<[^>]+>", "", t))) for l, i, t in items]


def rewrite(body, where):
    """where: 'index' | 'page'"""
    site = CFG.get("sibling_sites", {})

    def fix(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#|data:)", url):
            return m.group(0)
        u = url
        if where == "index":
            u = re.sub(r"^documents/([\w\-]+)\.md(#.*)?$", r"pages/\1.html\2", u)
            u = re.sub(r"^DOWNLOADS\.md(#.*)?$", r"downloads.html\1", u)
        else:
            x = re.match(r"^\.\./\.\./([\w\-]+)/documents/([\w\-]+)\.md(#.*)?$", u)
            if x and x.group(1) in site:
                u = f"{site[x.group(1)]}pages/{x.group(2)}.html{x.group(3) or ''}"
            else:
                u = re.sub(r"^([\w\-]+)\.md(#.*)?$", r"\1.html\2", u)
                u = re.sub(r"^(images|attachments)/", r"../documents/\1/", u)
                u = re.sub(r"^\.\./(downloads|media)/", r"../\1/", u)
                u = re.sub(r"^\.\./DOWNLOADS\.md(#.*)?$", r"../downloads.html\1", u)
        return f'{attr}="{u}"'

    body = re.sub(r'\b(href|src)="([^"]+)"', fix, body)
    # 视频附件 → 内嵌播放器（保留下载链接）
    body = re.sub(r'🎬 <a href="([^"]+\.mp4)">([^<]+)</a>',
                  r'<video class="doc-video" controls preload="metadata" src="\1"></video><span class="video-name">🎬 <a href="\1">\2</a></span>',
                  body)
    # 宽表格横向滚动
    body = re.sub(r"<table(?! class=\"grid\")", '<div class="table-scroll"><table', body)
    body = re.sub(r"</table>", "</table></div>", body)
    body = body.replace('<div class="table-scroll"><table class="grid"', '<table class="grid"')
    return body


def fix_grid_close(body):
    # grid 表格没有被包进 table-scroll，上面的 </table></div> 替换对它多了一个 </div>
    out, depth = [], []
    for tok in re.split(r'(<div class="table-scroll"><table|<table class="grid"|</table></div>)', body):
        if tok == '<div class="table-scroll"><table':
            depth.append("s"); out.append(tok)
        elif tok == '<table class="grid"':
            depth.append("g"); out.append(tok)
        elif tok == "</table></div>":
            kind = depth.pop() if depth else "s"
            out.append("</table></div>" if kind == "s" else "</table>")
        else:
            out.append(tok)
    return "".join(out)


def esc(s):
    return html.escape(s, quote=True)


def header(prefix):
    links = " · ".join(f'<a href="{esc(u if u.startswith("http") else prefix + u)}">{esc(t)}</a>' for t, u in CFG["header_links"])
    return (f'<header class="page-header"><a class="project" href="{prefix}index.html"><span>{esc(CFG["org"])} / </span>{esc(CFG["repo"])}</a>'
            f'<nav class="header-links">{links}</nav></header>')


def download_sections():
    """DOWNLOADS.md 的二级标题 → 侧栏 Downloads 分组（自动跟随下载页，无需另外维护）"""
    p = os.path.join(ROOT, "DOWNLOADS.md")
    if not os.path.exists(p):
        return []
    return [(i, t) for l, i, t in toc_of(md.render(open(p).read())) if l == 2]


def pages_box(prefix, current=None):
    groups, bases = {}, {}
    for d in INDEX:
        b = d.get("base", d["slug"])
        if b not in bases:
            bases[b] = []
            groups.setdefault(d["category"], []).append(b)
        bases[b].append(d)
    out = ['<div class="side-box"><h2>Documents</h2>']
    for cat in CFG["category_order"]:
        sections = download_sections() if cat == "download" else []
        if cat not in groups and not sections:
            continue
        out.append(f'<h3>{esc(CFG["category_names"].get(cat, cat))}</h3><ul>')
        for i, t in sections:
            out.append(f'<li><a href="{prefix}downloads.html#{esc(i)}">{esc(t)}</a></li>')
        for b in groups.get(cat, []):
            docs = sorted(bases[b], key=lambda d: d.get("lang") != "EN")  # 英文优先作为标题链接
            main = docs[0]
            cls = ' class="current"' if any(d["slug"] == current for d in docs) else ""
            langs = " ".join(f'<a class="lang{" on" if d["slug"] == current else ""}" href="{prefix}pages/{d["slug"]}.html">{esc(d["lang"])}</a>' for d in docs)
            out.append(f'<li{cls}><a href="{prefix}pages/{main["slug"]}.html">{esc(main.get("nav_title", main["title"]))}</a> {langs}</li>')
        out.append("</ul>")
    out.append("</div>")
    return "".join(out)


def about_box():
    a = CFG["about"]
    links = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in a["links"])
    topics = "".join(f'<span class="topic">{esc(t)}</span>' for t in a.get("topics", []))
    return (f'<div class="side-box"><h2>About</h2><p>{esc(a["description"])}</p>'
            f'<ul class="about-links">{links}</ul><div class="topics">{topics}</div></div>')


def toc_box(toc):
    if len(toc) < 3:
        return ""
    lis = "".join(f'<li class="l{l}"><a href="#{i}">{esc(t)}</a></li>' for l, i, t in toc)
    return f'<div class="side-box toc"><h2>On this page</h2><ul>{lis}</ul></div>'


def shell(title, prefix, label, body, side, desc=""):
    return f"""<!doctype html>
<html lang="{CFG.get('lang', 'en')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc or CFG['about']['description'])}">
<link rel="stylesheet" href="{prefix}assets/style.css"></head>
<body>{header(prefix)}
<main class="page-wrap"><div class="layout">
<section class="document"><div class="document-label">{label}</div>
<article class="markdown-body">
{body}
</article></section>
<aside class="sidebar">{side}</aside>
</div>
<footer class="page-footer">{CFG['footer']}</footer></main>
</body></html>
"""


def build():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "pages"))
    os.makedirs(os.path.join(OUT, "assets"))
    shutil.copy(os.path.join(ROOT, "site", "style.css"), os.path.join(OUT, "assets", "style.css"))
    for d in ("downloads", "media", "documents"):
        if os.path.isdir(os.path.join(ROOT, d)):
            shutil.copytree(os.path.join(ROOT, d), os.path.join(OUT, d),
                            ignore=shutil.ignore_patterns("*.md", "index.json"))
    if os.path.isdir(os.path.join(ROOT, "sdk")):
        os.makedirs(os.path.join(OUT, "sdk"))
        for fn in ("SHA256SUMS.txt", "versions.json"):
            if os.path.exists(os.path.join(ROOT, "sdk", fn)):
                shutil.copy(os.path.join(ROOT, "sdk", fn), os.path.join(OUT, "sdk", fn))
    open(os.path.join(OUT, ".nojekyll"), "w").close()

    readme = open(os.path.join(ROOT, "README.md")).read()
    readme = re.sub(r"<!--.*?-->", "", readme, flags=re.S)
    body = fix_grid_close(rewrite(md.render(readme), "index"))
    label = esc(CFG["index_label"])
    open(os.path.join(OUT, "index.html"), "w").write(
        shell(CFG["title"], "", label, body, about_box() + pages_box("")))

    if os.path.exists(os.path.join(ROOT, "DOWNLOADS.md")):
        body = fix_grid_close(rewrite(md.render(open(os.path.join(ROOT, "DOWNLOADS.md")).read()), "index"))
        open(os.path.join(OUT, "downloads.html"), "w").write(
            shell(f'Downloads · {CFG["title"]}', "", '<span><a href="index.html">' + esc(CFG["repo"]) + '</a> / <strong>DOWNLOADS.md</strong></span>',
                  body, toc_box(toc_of(body)) + pages_box("")))

    for d in INDEX:
        src = open(os.path.join(ROOT, "documents", d["slug"] + ".md")).read()
        body = fix_grid_close(rewrite(md.render(src), "page"))
        meta = []
        if d.get("updated"):
            meta.append(f'Updated {esc(d["updated"])}')
        if d.get("revision"):
            meta.append(f'rev {esc(str(d["revision"]))}')
        label = (f'<span><a href="../index.html">{esc(CFG["repo"])}</a> / documents / <strong>{esc(d["slug"])}.md</strong></span>'
                 f'<span class="meta">{" · ".join(meta)}</span>')
        side = pages_box("../", d["slug"]) + toc_box(toc_of(body))
        open(os.path.join(OUT, "pages", d["slug"] + ".html"), "w").write(
            shell(f'{d["title"]} · {CFG["title"]}', "../", label, body, side))
    print(f"built {OUT}: index + {len(INDEX)} pages")


if __name__ == "__main__":
    build()
