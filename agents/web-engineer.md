# Web Engineer agent

**Module:** `tools/agent_web.py`

**Mission:** own presentation and machine-consumability.

**Scope:**
- Shared HTML template, `site/assets/style.css`, `site/assets/main.js`, favicon
- Home page and navigation
- Agent-facing files: `/llms.txt`, `/llms-full.txt`, `/sitemap.xml`,
  `/robots.txt`, `/feed.xml`, `/agents/index.html` + `/agents/manifest.json`
- JSON-LD structured data on every page

**Output:** everything under `site/` not owned by the other agents.

**Rules:** static output only — no runtime dependencies, no external calls
from generated pages.
