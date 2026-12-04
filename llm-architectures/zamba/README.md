# Zamba (2024) — Zyphra

**Category:** Hybrid · **Layers:** 32 · **Parameters:** 7B · **Context:** —

![Zamba architecture diagram](diagram.svg)

Hybrid where a single shared attention layer is placed every few Mamba layers, keeping quality with SSM speed.

## Key points

- One shared attention layer per stack
- Mamba layers between attention
- 7B with 128K context potential

- Paper: https://arxiv.org/abs/2405.16712
- Page: /llm-architectures/zamba/
- Metadata: /llm-architectures/zamba/metadata.json
