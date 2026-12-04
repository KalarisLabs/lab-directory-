# Performer (2020) — Google

**Category:** Encoder-only · **Layers:** 12 · **Parameters:** 257M · **Context:** 2048 tokens

![Performer architecture diagram](diagram.svg)

Approximates softmax attention with kernel feature maps (FAVOR+) for linear-time attention.

## Key points

- Kernelized attention via random features
- Linear memory and compute in sequence length
- Preserves softmax quality approximately

- Paper: https://arxiv.org/abs/2009.14794
- Page: /llm-architectures/performer/
- Metadata: /llm-architectures/performer/metadata.json
