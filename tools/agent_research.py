"""Research Curator agent: builds library section pages, labs, papers,
landscape, roadmaps, glossary, writing, and all site/data/*.json catalogs."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import esc, page, write_text, write_json, item_list
from data_catalog import (LIBRARY, LABS, LANDSCAPE_COMPANIES, LANDSCAPE_LABS,
                          ROADMAPS, GLOSSARY, WRITING)

POST_BODIES = {
 "why-agents-need-llms-txt": "Agents don't browse homepages; they fetch indexes. llms.txt gives a model a curated map of a site in one request, with links and one-line descriptions. This site ships llms.txt, llms-full.txt, a sitemap, an RSS feed, and JSON endpoints so an agent can load exactly the slice it needs.",
 "fanout-vs-single-query": "A single query gets a single answer. Fan-out decomposes one intent into many sub-queries — definitions, comparisons, edge cases — and merges the results. Retrieval systems and agents both work better when the query is fanned out deliberately instead of left to the model's first guess.",
 "designing-an-architecture-library": "One directory per architecture scales better than one giant page: each entry owns its diagram image, metadata.json, README.md, and HTML page, and the whole library is indexable via a single architectures.json. Agents can list the directory and fetch only the entry they need.",
 "evals-before-features": "An eval set is a test suite for behavior. Before adding a feature to an agent or prompt, write the eval that would catch a regression; otherwise you are shipping vibes.",
 "kv-cache-is-the-bottleneck": "At inference time, serving cost is dominated by moving the KV cache through memory, not by FLOPs. PagedAttention and friends attack memory waste; quantization and GQA shrink the cache itself. Optimize memory movement first.",
 "moe-vs-dense": "MoE models activate only a fraction of parameters per token, so they give large-model quality at small-model inference cost — but they need more memory to hold all experts. Dense models are simpler to serve and fine-tune. Pick by bottleneck: throughput vs memory vs simplicity.",
 "ssm-vs-attention": "State-space models replace attention with a linear recurrence: linear cost in sequence length, but sometimes weaker in-context recall. Hybrids (Jamba, Griffin, Zamba) keep a little attention for quality and SSM for speed.",
 "rag-chunking-matters": "Retrieval quality is mostly a data problem: chunk size, overlap, metadata, and reranking decide what the model sees. Swap the embedding model last, after the chunking is right.",
 "small-models-big-deal": "Distilled 3B–8B models cover the majority of production tasks at a fraction of the cost. Start small, measure with evals, and scale up only where the small model fails.",
 "reasoning-is-test-time-compute": "Reasoning models spend extra compute at inference — long chains of thought, search, verification — trading latency for accuracy. Budget forcing and s1-style methods show the tradeoff is controllable.",
 "multi-agent-builds": "Large generation jobs benefit from specialist passes: one agent curates data, another designs structure, another renders, another validates. Each pass is reproducible and independently re-runnable — which is exactly how this site was built.",
 "agent-consumable-sites": "If agents are your consumers, make the site legible to them: llms.txt for the index, JSON endpoints for data, per-page metadata.json, clean markdown mirrors, and a sitemap. Machines should never have to scrape HTML to get structured facts.",
}

def build():
    # Library sections
    catalog = {}
    for key, (title, tagline, items) in LIBRARY.items():
        cards = "".join(
            f'<a class="card" href="/library/{key}/"><b>{esc(title)}</b><span>{len(items)} resources</span></a>'
            for _ in [0])  # placeholder replaced below
        body = f"""<h1>Library — {esc(title)}</h1>
<p class="muted">{esc(tagline)} {len(items)} resources.</p>
{item_list(items)}
"""
        page(f"library/{key}/index.html", f"Library — {title}", body,
             f"{len(items)} curated {title.lower()} resources.",
             jsonld={"@context": "https://schema.org", "@type": "CollectionPage",
                     "name": title, "numberOfItems": len(items)})
        catalog[key] = {"title": title, "tagline": tagline,
                        "count": len(items),
                        "items": [{"name": n, "url": u, "note": t} for n, u, t in items]}
    lib_cards = "".join(
        f'<a class="card" href="/library/{k}/"><b>{esc(v[0])}</b><span>{len(v[2])} resources</span></a>'
        for k, v in LIBRARY.items())
    page("library/index.html", "Library",
         f'<h1>Library</h1><p class="muted">Nine curated sections.</p><div class="cards">{lib_cards}</div>',
         "Curated library: books, people, papers, blogs, articles, newsletters, communities, tools, media.")

    # Labs
    lab_cards = "".join(f'<a class="card" href="/labs/{s}/"><b>{esc(n)}</b><span>{esc(d)}</span></a>' for s, n, d in LABS)
    page("labs/index.html", "Labs", f'<h1>Interactive labs</h1><p class="muted">{len(LABS)} hands-on tools.</p><div class="cards">{lab_cards}</div>',
         f"{len(LABS)} interactive labs.")
    for s, n, d in LABS:
        page(f"labs/{s}/index.html", f"Lab — {n}",
             f'<nav class="muted"><a href="/labs/">Labs</a> / {esc(n)}</nav><h1>{esc(n)}</h1><p>{esc(d)}</p>',
             d)
    write_json("data/labs.json", [{"slug": s, "name": n, "note": d} for s, n, d in LABS])

    # Papers: reading order + calendar view
    papers = LIBRARY["papers"][2]
    body = f'<h1>Papers</h1><h2>Reading order</h2><p class="muted">{len(papers)} papers, prerequisite order.</p>{item_list(papers)}'
    page("papers/index.html", "Papers", body, f"{len(papers)} foundational papers in reading order.")
    cal = "".join(f"<tr><td>{i+1}</td><td><a href='{esc(u)}'>{esc(n)}</a></td><td class='muted'>{esc(t)}</td></tr>"
                  for i, (n, u, t) in enumerate(papers))
    page("papers/calendar.html", "Paper calendar",
         f'<h1>Paper calendar</h1><p class="muted">One paper at a time, in reading order.</p><table><tr><th>#</th><th>Paper</th><th>Why</th></tr>{cal}</table>',
         "Daily paper calendar in reading order.")

    # Landscape
    comp = item_list(LANDSCAPE_COMPANIES)
    labs = item_list(LANDSCAPE_LABS)
    page("landscape/index.html", "Research landscape",
         f'<h1>Research landscape</h1><h2>Companies</h2>{comp}<h2>Labs</h2>{labs}',
         "Companies and labs shaping AI.")
    write_json("data/landscape.json", {
        "companies": [{"name": n, "url": u, "note": t} for n, u, t in LANDSCAPE_COMPANIES],
        "labs": [{"name": n, "url": u, "note": t} for n, u, t in LANDSCAPE_LABS]})

    # Roadmaps
    cards = "".join(f'<a class="card" href="/roadmaps/{s}/"><b>{esc(n)}</b><span>{esc(d)}</span></a>' for s, n, d in ROADMAPS)
    page("roadmaps/index.html", "Roadmaps", f'<h1>Learning paths</h1><div class="cards">{cards}</div>', "Learning paths in order.")
    steps = {
     "ai-research": ["Math foundations", "Classical ML", "Neural networks", "Language models", "Alignment & RL", "Frontier topics"],
     "system-design": ["Foundations", "Storage", "Training systems", "Inference systems", "Agent systems", "Reliability"],
     "inference-engineering": ["Latency anatomy", "Memory", "Batching", "Acceleration", "Serving design", "Measurement"],
     "ml-math": ["Linear algebra", "Probability", "Optimization", "Learning theory", "Deep learning math", "LLM-relevant math"],
     "agent-engineering": ["Agent loop", "Tools & MCP", "Memory", "Planning", "Evals", "Shipping"],
    }
    for s, n, d in ROADMAPS:
        ol = "".join(f"<li>{esc(x)}</li>" for x in steps[s])
        page(f"roadmaps/{s}/index.html", f"Roadmap — {n}",
             f'<nav class="muted"><a href="/roadmaps/">Roadmaps</a> / {esc(n)}</nav><h1>{esc(n)}</h1><p>{esc(d)}</p><ol>{ol}</ol>', d)
    write_json("data/roadmaps.json", [{"slug": s, "name": n, "note": d, "steps": steps[s]} for s, n, d in ROADMAPS])

    # Glossary
    rows = "".join(f"<tr><td><b>{esc(t)}</b></td><td>{esc(d)}</td></tr>" for t, d in GLOSSARY)
    page("glossary/index.html", "Glossary",
         f'<h1>Glossary</h1><p class="muted">{len(GLOSSARY)} terms.</p><table>{rows}</table>',
         f"{len(GLOSSARY)} core AI/LLM terms.")
    write_json("data/glossary.json", [{"term": t, "definition": d} for t, d in GLOSSARY])

    # Writing
    cards = "".join(f'<a class="card" href="/writing/{s}/"><b>{esc(n)}</b><span>{esc(d)}</span></a>' for s, n, d in WRITING)
    page("writing/index.html", "Writing", f'<h1>Writing</h1><p class="muted">Original field notes and archive posts.</p><div class="cards">{cards}</div>',
         "Original writing archive.")
    writing_items = []
    for s, n, d in WRITING:
        body_text = POST_BODIES[s]
        page(f"writing/{s}/index.html", n,
             f'<nav class="muted"><a href="/writing/">Writing</a> / {esc(n)}</nav><h1>{esc(n)}</h1><p>{esc(d)}.</p><p>{esc(body_text)}</p>',
             f"{n} — {d}.",
             jsonld={"@context": "https://schema.org", "@type": "BlogPosting", "headline": n, "description": d})
        writing_items.append({"slug": s, "title": n, "summary": d, "body": body_text,
                              "url": f"/writing/{s}/"})
    write_json("data/writing.json", writing_items)

    # Master catalog
    write_json("data/catalog.json", {
        "site": "fanout clone — agent-native AI engineering resource hub",
        "sections": catalog,
        "labs": len(LABS), "landscape": {"companies": len(LANDSCAPE_COMPANIES), "labs": len(LANDSCAPE_LABS)},
        "roadmaps": len(ROADMAPS), "glossary": len(GLOSSARY), "writing": len(WRITING)})
    total = sum(len(v[2]) for _, v in LIBRARY.items())
    print(f"[research-curator] library sections={len(LIBRARY)} total resources={total} labs={len(LABS)} posts={len(WRITING)}")

if __name__ == "__main__":
    build()
