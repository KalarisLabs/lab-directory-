# Mamba (S6) (2023) — CMU/Princeton

**Category:** State-space (SSM) · **Layers:** 64 · **Parameters:** 2.8B · **Context:** 1M tokens (theoretical)

![Mamba (S6) architecture diagram](diagram.svg)

Selective state space model with input-dependent SSM parameters, giving linear-time sequence modeling and long context.

## Key points

- Selective SSM: input-dependent transitions
- Hardware-aware parallel scan
- Linear scaling, 5x faster than Transformers

- Paper: https://arxiv.org/abs/2312.00752
- Page: /llm-architectures/mamba/
- Metadata: /llm-architectures/mamba/metadata.json
