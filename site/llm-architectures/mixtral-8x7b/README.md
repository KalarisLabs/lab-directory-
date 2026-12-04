# Mixtral 8x7B (2023) — Mistral AI

**Category:** Mixture-of-Experts · **Layers:** 32 · **Parameters:** 46.7B total / 12.9B active · **Context:** 32768 tokens

![Mixtral 8x7B architecture diagram](diagram.svg)

Sparse MoE with 8 expert FFNs per layer; a router picks 2 experts per token.

## Key points

- Sparse expert routing per token
- 6x faster inference than 70B dense
- Apache 2.0

- Paper: https://arxiv.org/abs/2401.04088
- Page: /llm-architectures/mixtral-8x7b/
- Metadata: /llm-architectures/mixtral-8x7b/metadata.json
