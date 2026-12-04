import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")

NAV = [
    ("Home", "/"),
    ("Courses", "/courses/"),
    ("Labs", "/labs/"),
    ("Papers", "/papers/"),
    ("Landscape", "/landscape/"),
    ("Roadmaps", "/roadmaps/"),
    ("Library", "/library/"),
    ("LLM Architectures", "/llm-architectures/"),
    ("Writing", "/writing/"),
    ("Glossary", "/glossary/"),
    ("For Agents", "/agents/"),
]

def esc(s):
    return html.escape(str(s), quote=True)

def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")
    return s or "item"

def page(rel_path, title, body, description="", jsonld=None):
    """Render a full HTML page and write it under SITE/rel_path."""
    nav = "\n".join(
        f'<a href="{esc(href)}"{" class=\"active\"" if href == "/" and rel_path == "index.html" else ""}>{esc(label)}</a>'
        for label, href in NAV
    )
    ld = ""
    if jsonld:
        ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>'
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
<link rel="alternate" type="application/rss+xml" title="Writing feed" href="/feed.xml">
{ld}
</head>
<body>
<header class="site-header">
<a class="brand" href="/">fanout<span>.clone</span></a>
<nav>{nav}</nav>
</header>
<main>
{body}
</main>
<footer class="site-footer">
<p>Static, agent-consumable resource hub. Machine-readable: <a href="/llms.txt">llms.txt</a> ·
<a href="/llms-full.txt">llms-full.txt</a> · <a href="/sitemap.xml">sitemap</a> ·
<a href="/data/catalog.json">catalog.json</a> · <a href="/agents/manifest.json">agent manifest</a>.</p>
</footer>
<script src="/assets/main.js"></script>
</body>
</html>
"""
    out = os.path.join(SITE, rel_path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    return "/" + rel_path.replace(os.sep, "/")

def write_text(rel_path, text):
    out = os.path.join(SITE, rel_path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)

def write_json(rel_path, obj):
    write_text(rel_path, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

def item_list(items, kind="li"):
    lis = []
    for name, url, note in items:
        lis.append(
            f'<li><a href="{esc(url)}" rel="noopener">{esc(name)}</a>'
            f'<span class="note">{esc(note)}</span></li>'
        )
    return f'<ul class="items">{"".join(lis)}</ul>'

CSS = """:root{--bg:#0f1420;--panel:#171e2e;--ink:#e8edf7;--muted:#9aa7c0;--accent:#6ee7b7;--accent2:#7aa2ff;--line:#26304a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 -apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif}
a{color:var(--accent2);text-decoration:none}a:hover{text-decoration:underline}
.site-header{display:flex;flex-wrap:wrap;gap:1rem;align-items:center;padding:.9rem 1.4rem;border-bottom:1px solid var(--line);position:sticky;top:0;background:rgba(15,20,32,.92);backdrop-filter:blur(6px);z-index:10}
.brand{font-weight:800;font-size:1.15rem;color:var(--ink)}.brand span{color:var(--accent)}
.site-header nav{display:flex;flex-wrap:wrap;gap:.2rem .9rem;font-size:.92rem}
.site-header nav a{color:var(--muted)}.site-header nav a:hover,.site-header nav a.active{color:var(--accent)}
main{max-width:1020px;margin:0 auto;padding:1.6rem 1.4rem 3rem}
h1{font-size:2rem;margin:.2rem 0 .6rem}h2{font-size:1.35rem;margin:2rem 0 .5rem;border-bottom:1px solid var(--line);padding-bottom:.3rem}
h3{font-size:1.05rem;margin:1.2rem 0 .3rem}.muted{color:var(--muted)}.note{color:var(--muted);font-size:.9rem;margin-left:.4rem}
ul.items{list-style:none;padding:0;margin:.6rem 0}ul.items li{padding:.45rem .6rem;border:1px solid var(--line);border-radius:8px;margin-bottom:.45rem;background:var(--panel)}
ul.items li a{font-weight:600}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:.8rem;margin:.8rem 0}
.card{border:1px solid var(--line);border-radius:10px;padding:.9rem 1rem;background:var(--panel);display:block;color:var(--ink)}
.card:hover{text-decoration:none;border-color:var(--accent)}.card b{display:block;margin-bottom:.2rem}.card span{color:var(--muted);font-size:.88rem}
.tag{display:inline-block;font-size:.75rem;border:1px solid var(--line);border-radius:999px;padding:.1rem .55rem;color:var(--muted);margin-right:.35rem}
table{border-collapse:collapse;width:100%;margin:.8rem 0}td,th{border:1px solid var(--line);padding:.45rem .6rem;text-align:left;font-size:.92rem}
img.diagram{max-width:100%;border:1px solid var(--line);border-radius:10px;background:#0b0f18}
.site-footer{border-top:1px solid var(--line);padding:1.2rem 1.4rem;color:var(--muted);font-size:.88rem;text-align:center}
.arch-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:.7rem}
.arch-grid a{color:var(--ink)}.arch-grid .card b{color:var(--accent2)}
.kv{display:grid;grid-template-columns:160px 1fr;gap:.25rem .8rem;font-size:.95rem}
.kv dt{color:var(--muted)}.kv dd{margin:0}
@media(max-width:640px){.kv{grid-template-columns:1fr}}
"""

JS = """// progressive enhancement: mark external links
for (const a of document.querySelectorAll('a[href^="http"]')) { a.target = "_blank"; a.rel = "noopener"; }
"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#0f1420"/><path d="M8 24V8h3v6h10V8h3v16h-3v-7H11v7z" fill="#6ee7b7"/></svg>"""

def write_assets():
    write_text("assets/style.css", CSS)
    write_text("assets/main.js", JS)
    write_text("assets/favicon.svg", FAVICON)
