# Building with multiple agents

This project is produced by an orchestrated multi-agent pipeline. Each agent
is a specialist module under `tools/` with a single responsibility, invoked
by the orchestrator `tools/run_all.py`. Agents never talk to each other
directly; they communicate through the shared data modules and the generated
`site/` output, which keeps every pass reproducible and independently
re-runnable.

## Agent roster

| Agent | Module | Role |
|---|---|---|
| Research Curator | `tools/agent_research.py` → `tools/data_catalog.py` | Curates every resource list (books, people, papers, blogs, articles, newsletters, communities, tools, media), labs, research landscape, roadmaps, glossary, and original writing. Emits `site/data/*.json` and all section pages. |
| Course Architect | `tools/agent_courses.py` → `tools/data_courses.py` | Designs the 5 course tracks, their modules and lessons; emits course pages and `site/data/courses.json`. |
| Architecture Librarian | `tools/agent_architectures.py` → `tools/data_architectures.py` | Maintains the LLM architecture library: 80+ architecture entries, each generating its own directory with an SVG diagram, HTML page, `metadata.json`, and `README.md`. Emits `site/data/architectures.json` and the index. |
| Web Engineer | `tools/agent_web.py` | Owns the HTML template, CSS/JS assets, home page, agent-consumability files (`llms.txt`, `llms-full.txt`, `sitemap.xml`, `robots.txt`, `feed.xml`, `/agents/` manifest), and wires all agent outputs together. |
| QA Agent | `tools/agent_qa.py` | Validates the generated site: architecture count ≥ 80, JSON validity, required files present, internal link integrity, `llms.txt`/`sitemap.xml` coverage, and agent-endpoint presence. Fails the build on any violation. |

## Run order

```
1. agent_research      (data + section pages)
2. agent_courses       (data + course pages)
3. agent_architectures (data + 80+ architecture directories)
4. agent_web           (template, home, feeds, llms.txt, sitemap, /agents/)
5. agent_qa            (validation gate)
```

## Re-running a single agent

```
python3 tools/agent_research.py
python3 tools/agent_courses.py
python3 tools/agent_architectures.py
python3 tools/agent_web.py
python3 tools/agent_qa.py
```

Agent docs live in `agents/*.md`.
