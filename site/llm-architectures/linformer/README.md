# Linformer (2020) — Meta/Stanford

**Category:** Encoder-only · **Layers:** 12 · **Parameters:** 41M · **Context:** 4096 tokens

![Linformer architecture diagram](diagram.svg)

Projects the keys and values to a lower dimension, giving linear-complexity self-attention.

## Key points

- Low-rank projection of K and V
- Linear attention with minimal loss
- Simple and effective speedup

- Paper: https://arxiv.org/abs/2006.04768
- Page: /llm-architectures/linformer/
- Metadata: /llm-architectures/linformer/metadata.json
