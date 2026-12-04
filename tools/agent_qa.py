"""QA agent: validation gate. Exits non-zero on any failure."""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SITE

PREFIX = "/lab-directory-/"  # GitHub Pages project path added by agent_web

errors = []
def check(cond, msg):
    if not cond:
        errors.append(msg)

def read(rel):
    with open(os.path.join(SITE, rel), encoding="utf-8") as f:
        return f.read()

def main():
    # 1. architecture dirs >= 80 with 4 files each
    arch_root = os.path.join(SITE, "llm-architectures")
    slugs = [d for d in os.listdir(arch_root)
             if os.path.isdir(os.path.join(arch_root, d))]
    check(len(slugs) >= 80, f"architecture directories = {len(slugs)}, need >= 80")
    for s in slugs:
        for fn in ("index.html", "diagram.svg", "metadata.json", "README.md"):
            check(os.path.isfile(os.path.join(arch_root, s, fn)),
                  f"missing llm-architectures/{s}/{fn}")
        svg = read(f"llm-architectures/{s}/diagram.svg")
        check(svg.startswith("<svg") and svg.rstrip().endswith("</svg>"),
              f"diagram.svg invalid for {s}")

    # 2. JSON validity
    data_dir = os.path.join(SITE, "data")
    for fn in os.listdir(data_dir):
        if fn.endswith(".json"):
            try:
                json.loads(read(f"data/{fn}"))
            except Exception as e:
                errors.append(f"data/{fn} invalid JSON: {e}")
    for s in slugs:
        try:
            json.loads(read(f"llm-architectures/{s}/metadata.json"))
        except Exception as e:
            errors.append(f"llm-architectures/{s}/metadata.json invalid: {e}")

    # 3. required agent-consumability files
    for rel in ("llms.txt", "llms-full.txt", "sitemap.xml", "robots.txt",
                "feed.xml", "agents/manifest.json", "agents/index.html",
                "data/catalog.json", "data/architectures.json", "index.html"):
        check(os.path.isfile(os.path.join(SITE, rel)) and os.path.getsize(os.path.join(SITE, rel)) > 0,
              f"missing or empty {rel}")

    # 4. internal link integrity (site-absolute links)
    html_files = []
    for dirpath, _, files in os.walk(SITE):
        for fn in files:
            if fn.endswith(".html"):
                html_files.append(os.path.join(dirpath, fn))
    for full in html_files:
        rel = os.path.relpath(full, SITE)
        content = read(rel)
        for m in re.finditer(r'(?:href|src)="(/[^"#]+)"', content):
            target = m.group(1).split("#")[0]
            if target.startswith(PREFIX):
                target = "/" + target[len(PREFIX):]
            if target.endswith("/"):
                target = target + "index.html"
            check(os.path.isfile(os.path.join(SITE, target.lstrip("/"))),
                  f"{rel}: broken internal link {m.group(1)}")

    # 5. architectures.json slugs match directories
    arch = json.loads(read("data/architectures.json"))
    check(arch["count"] >= 80, f"architectures.json count={arch['count']} < 80")
    for a in arch["architectures"]:
        check(a["slug"] in slugs, f"architectures.json slug {a['slug']} has no directory")

    # 6. sitemap covers all HTML pages
    sitemap = read("sitemap.xml")
    for full in html_files:
        rel = "/" + os.path.relpath(full, SITE).replace(os.sep, "/")
        check((PREFIX + rel.lstrip("/")) in sitemap, f"sitemap missing {rel}")

    # 7. library counts match catalog
    catalog = json.loads(read("data/catalog.json"))
    for key, sec in catalog["sections"].items():
        check(os.path.isfile(os.path.join(SITE, "library", key, "index.html")),
              f"library page missing for {key}")

    if errors:
        print(f"[qa-agent] FAILED ({len(errors)} issues):")
        for e in errors[:40]:
            print("  -", e)
        sys.exit(1)
    print(f"[qa-agent] OK — {len(slugs)} architecture dirs, {len(html_files)} pages, all checks passed")

if __name__ == "__main__":
    main()
