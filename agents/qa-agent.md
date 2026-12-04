# QA agent

**Module:** `tools/agent_qa.py`

**Mission:** gate the build. The pipeline fails if any check fails.

**Checks:**
1. `site/llm-architectures/` contains ≥ 80 architecture directories, each with
   `index.html`, `diagram.svg`, `metadata.json`, `README.md`
2. All `site/data/*.json` parse as valid JSON
3. `llms.txt`, `llms-full.txt`, `sitemap.xml`, `robots.txt`, `feed.xml`,
   `agents/manifest.json` exist and are non-empty
4. Every internal link in generated HTML resolves to an existing file
5. Every architecture slug in `data/architectures.json` has a directory
6. `sitemap.xml` covers all generated HTML pages
7. Counts per library section match the catalog data
