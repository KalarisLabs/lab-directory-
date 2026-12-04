"""Architecture Librarian agent: builds site/llm-architectures/<slug>/ for every
architecture in data_architectures.py — HTML page, diagram.svg image,
metadata.json, README.md — plus the index page and data/architectures.json."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SITE, esc, page, write_text, write_json
from data_architectures import ARCHITECTURES, CATEGORY_LABELS, BLOCK_LABELS

CAT_COLOR = {
 "encoder-only": "#7aa2ff", "decoder-only": "#6ee7b7", "encoder-decoder": "#c792ea",
 "mixture-of-experts": "#ffb86b", "state-space": "#5ad4e6", "hybrid": "#f78fb3",
 "multimodal": "#ffd166", "diffusion": "#ff6b6b", "reasoning": "#ffd700",
 "inference-system": "#aab4c8",
}
BLOCK_TEXT = {
 "encdec": "Attention block", "encoder": "Self-attention block", "decoder": "Causal attention block",
 "moe": "MoE block (routed experts)", "ssm": "SSM block (selective state)", "hybrid": "Mixed attn + SSM block",
 "multimodal": "LLM block", "diffusion": "Denoising block", "reasoning": "Reasoning block",
 "system": "System component",
}

def _box(x, y, w, h, label, sub, color, fs=15):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#171e2e" stroke="{color}" stroke-width="2"/>'
            f'<text x="{x+w/2}" y="{y+h/2-4}" fill="#e8edf7" font-size="{fs}" text-anchor="middle" font-family="sans-serif">{esc(label)}</text>'
            + (f'<text x="{x+w/2}" y="{y+h/2+16}" fill="#9aa7c0" font-size="{fs-4}" text-anchor="middle" font-family="sans-serif">{esc(sub)}</text>' if sub else ""))

def _arrow(x1, y1, x2, y2, color="#9aa7c0"):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.5"/>'
            f'<polygon points="{x2},{y2} {x2-9},{y2-5} {x2-9},{y2+5}" fill="{color}"/>')

def make_svg(a):
    slug, name, year, org, cat, block, layers, params, ctx, paper, desc, points = a
    color = CAT_COLOR.get(cat, "#6ee7b7")
    W, H = 1200, 675
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(name)} architecture diagram">',
             f'<rect width="{W}" height="{H}" fill="#0b0f18"/>',
             f'<text x="40" y="52" fill="#e8edf7" font-size="30" font-weight="700" font-family="sans-serif">{esc(name)} ({year})</text>',
             f'<text x="40" y="80" fill="#9aa7c0" font-size="15" font-family="sans-serif">{esc(org)} · {esc(CATEGORY_LABELS.get(cat, cat))} · {esc(BLOCK_LABELS.get(block, block))}</text>',
             f'<rect x="{W-250}" y="30" width="210" height="34" rx="17" fill="none" stroke="{color}" stroke-width="2"/>',
             f'<text x="{W-145}" y="52" fill="{color}" font-size="14" text-anchor="middle" font-family="sans-serif">{esc(CATEGORY_LABELS.get(cat, cat))}</text>']
    cy = 330
    if block == "encdec":
        parts.append(_box(40, cy-60, 150, 120, "Input", "tokens", color))
        parts.append(_arrow(190, cy, 240, cy))
        parts.append(_box(240, cy-90, 170, 180, "Encoder", f"{layers} blocks", color))
        parts.append(_arrow(410, cy, 470, cy, color))
        parts.append(_box(470, cy-90, 190, 180, "Decoder", f"{layers} blocks", color))
        parts.append(_arrow(560, cy-90, 560, cy-120, color))
        parts.append(f'<text x="575" y="{cy-125}" fill="{color}" font-size="12" font-family="sans-serif">cross-attention</text>')
        parts.append(_arrow(660, cy, 720, cy))
        parts.append(_box(720, cy-60, 150, 120, "LM Head", "logits", color))
        parts.append(_arrow(870, cy, 920, cy))
        parts.append(_box(920, cy-60, 150, 120, "Output", "text", color))
        parts.append(_box(470, cy+130, 190, 70, "× N layers", "stacked", color, 13))
    elif block == "multimodal":
        parts.append(_box(40, cy-60, 170, 120, "Image", "patches", color))
        parts.append(_arrow(210, cy, 260, cy))
        parts.append(_box(260, cy-60, 180, 120, "Vision encoder", "frozen / trained", color))
        parts.append(_arrow(440, cy, 490, cy))
        parts.append(_box(490, cy-60, 150, 120, "Projector", "to text space", color))
        parts.append(_arrow(640, cy, 690, cy))
        parts.append(_box(690, cy-90, 180, 180, "LLM", f"{layers} blocks", color))
        parts.append(_arrow(870, cy, 920, cy))
        parts.append(_box(920, cy-60, 150, 120, "Output", "text", color))
    elif block == "diffusion":
        parts.append(_box(40, cy-60, 160, 120, "Noisy tokens", "t = T", color))
        for i in range(4):
            parts.append(_arrow(200 + i*170, cy, 250 + i*170, cy))
            parts.append(_box(250 + i*170, cy-70, 140, 140, f"Denoise", f"step {i+1}", color))
        parts.append(_arrow(200 + 4*170, cy, 920, cy))
        parts.append(_box(920, cy-60, 150, 120, "Clean text", "t = 0", color))
    elif block == "system":
        parts.append(_box(40, cy-60, 180, 120, "Requests", "batch", color))
        parts.append(_arrow(220, cy, 270, cy))
        parts.append(_box(270, cy-60, 200, 120, "Scheduler", "paging / routing", color))
        parts.append(_arrow(470, cy, 520, cy))
        parts.append(_box(520, cy-60, 200, 120, "Engine", "attention + KV", color))
        parts.append(_arrow(720, cy, 770, cy))
        parts.append(_box(770, cy-60, 180, 120, "KV cache", "paged blocks", color))
        parts.append(_arrow(950, cy, 990, cy))
        parts.append(_box(990, cy-60, 160, 120, "Tokens", "streamed", color))
    else:
        parts.append(_box(40, cy-55, 140, 110, "Tokens", "input", color))
        parts.append(_arrow(180, cy, 225, cy))
        parts.append(_box(225, cy-55, 150, 110, "Embedding", "+ positions", color))
        n_draw = min(int(layers) if str(layers).isdigit() else 6, 6)
        bx = 420
        parts.append(_arrow(375, cy, bx, cy))
        for i in range(n_draw):
            parts.append(_box(bx + i*115, cy-65, 100, 130, f"Block {i+1}", BLOCK_TEXT.get(block, "block")[:22], color, 12))
            if i < n_draw - 1:
                parts.append(_arrow(bx + i*115 + 100, cy, bx + (i+1)*115, cy))
        last_x = bx + (n_draw-1)*115 + 100
        if str(layers).isdigit() and int(layers) > n_draw:
            parts.append(f'<text x="{last_x+45}" y="{cy+6}" fill="#9aa7c0" font-size="16" text-anchor="middle" font-family="sans-serif">×{layers}</text>')
            last_x += 90
        parts.append(_arrow(last_x, cy, last_x + 45, cy))
        parts.append(_box(last_x + 45, cy-55, 130, 110, "Final norm", "", color))
        parts.append(_arrow(last_x + 175, cy, last_x + 220, cy))
        parts.append(_box(last_x + 220, cy-55, 140, 110, "LM Head", "logits", color))
    parts.append(f'<text x="40" y="{H-24}" fill="#5b6780" font-size="13" font-family="sans-serif">Diagram: {esc(name)} — {esc(CATEGORY_LABELS.get(cat, cat))} · {esc(str(params))} params · context {esc(str(ctx))}</text>')
    parts.append("</svg>")
    return "".join(parts)

def build():
    os.makedirs(os.path.join(SITE, "llm-architectures"), exist_ok=True)
    index_cards = []
    all_meta = []
    for a in ARCHITECTURES:
        slug, name, year, org, cat, block, layers, params, ctx, paper, desc, points = a
        d = os.path.join(SITE, "llm-architectures", slug)
        os.makedirs(d, exist_ok=True)
        svg = make_svg(a)
        with open(os.path.join(d, "diagram.svg"), "w", encoding="utf-8") as f:
            f.write(svg)
        meta = {
            "slug": slug, "name": name, "year": year, "organization": org,
            "category": CATEGORY_LABELS.get(cat, cat), "layers": layers,
            "parameters": params, "context": ctx, "paper": paper,
            "description": desc, "key_points": points,
            "diagram": f"/llm-architectures/{slug}/diagram.svg",
            "page": f"/llm-architectures/{slug}/",
        }
        write_json(f"llm-architectures/{slug}/metadata.json", meta)
        readme = f"""# {name} ({year}) — {org}

**Category:** {CATEGORY_LABELS.get(cat, cat)} · **Layers:** {layers} · **Parameters:** {params} · **Context:** {ctx}

![{name} architecture diagram](diagram.svg)

{desc}

## Key points

""" + "\n".join(f"- {p}" for p in points) + f"""

- Paper: {paper}
- Page: /llm-architectures/{slug}/
- Metadata: /llm-architectures/{slug}/metadata.json
"""
        write_text(f"llm-architectures/{slug}/README.md", readme)
        pts = "".join(f"<li>{esc(p)}</li>" for p in points)
        body = f"""<nav class="muted"><a href="/llm-architectures/">LLM Architectures</a> / {esc(name)}</nav>
<h1>{esc(name)} <span class="tag">{esc(year)}</span></h1>
<p class="muted">{esc(org)} · {esc(CATEGORY_LABELS.get(cat, cat))}</p>
<p><img class="diagram" src="/llm-architectures/{slug}/diagram.svg" alt="{esc(name)} architecture diagram"></p>
<dl class="kv">
<dt>Category</dt><dd>{esc(CATEGORY_LABELS.get(cat, cat))}</dd>
<dt>Layers</dt><dd>{esc(layers)}</dd>
<dt>Parameters</dt><dd>{esc(params)}</dd>
<dt>Context</dt><dd>{esc(ctx)}</dd>
<dt>Paper</dt><dd><a href="{esc(paper)}">{esc(paper)}</a></dd>
<dt>Machine-readable</dt><dd><a href="/llm-architectures/{slug}/metadata.json">metadata.json</a> · <a href="/llm-architectures/{slug}/README.md">README.md</a></dd>
</dl>
<h2>Overview</h2><p>{esc(desc)}</p>
<h2>Key points</h2><ul class="items">{pts}</ul>
"""
        page(f"llm-architectures/{slug}/index.html", f"{name} — LLM Architecture Library",
             body, desc,
             jsonld={"@context": "https://schema.org", "@type": "TechArticle",
                     "headline": name, "author": {"@type": "Organization", "name": org},
                     "datePublished": f"{year}", "description": desc})
        all_meta.append(meta)
        index_cards.append((slug, name, CATEGORY_LABELS.get(cat, cat), desc))
    cards = "".join(
        f'<a class="card" href="/llm-architectures/{s}/"><b>{esc(n)}</b><span>{esc(c)} · {esc(d)}</span></a>'
        for s, n, c, d in sorted(index_cards, key=lambda x: x[1]))
    body = f"""<h1>LLM Architecture Library</h1>
<p class="muted">{len(all_meta)} architectures, one directory each. Every entry has an HTML page,
an SVG diagram image, <code>metadata.json</code>, and <code>README.md</code>.</p>
<p>Machine-readable index: <a href="/data/architectures.json">architectures.json</a></p>
<div class="arch-grid">{cards}</div>
"""
    page("llm-architectures/index.html", "LLM Architecture Library", body,
         f"{len(all_meta)} LLM architectures with diagrams and metadata.",
         jsonld={"@context": "https://schema.org", "@type": "CollectionPage",
                 "name": "LLM Architecture Library", "numberOfItems": len(all_meta)})
    write_json("data/architectures.json", {
        "count": len(all_meta),
        "categories": sorted(set(CATEGORY_LABELS.get(a[4], a[4]) for a in ARCHITECTURES)),
        "architectures": all_meta})
    print(f"[architecture-librarian] generated {len(all_meta)} architecture directories")

if __name__ == "__main__":
    build()
