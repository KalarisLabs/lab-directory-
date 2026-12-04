# Architecture Librarian agent

**Module:** `tools/agent_architectures.py`, data in `tools/data_architectures.py`

**Mission:** maintain the LLM architecture library — one directory per
architecture under `site/llm-architectures/<slug>/`, each containing:

- `index.html` — rendered architecture page (with JSON-LD)
- `diagram.svg` — generated architecture diagram image
- `metadata.json` — machine-readable metadata
- `README.md` — markdown reference card

**Coverage:** 80+ architectures spanning encoder-only, decoder-only,
encoder-decoder, mixture-of-experts, state-space models, hybrid,
multimodal, diffusion-LLM, reasoning, and inference-system entries.

**Output:** per-architecture directories + `site/llm-architectures/index.html`
+ `site/data/architectures.json`.

**Rules:** descriptions and key points are original summaries; papers are
linked, not reproduced.
