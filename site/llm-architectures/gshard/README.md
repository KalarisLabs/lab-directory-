# GShard (2020) — Google

**Category:** Mixture-of-Experts · **Layers:** 64 · **Parameters:** 600B · **Context:** 2048 tokens

![GShard architecture diagram](diagram.svg)

Scales MoE to 600B parameters with conditional computation and a differentiable load-balancing loss.

## Key points

- MoE layers in Transformer FFNs
- Capacity factor controls sparsity
- Multilingual translation at scale

- Paper: https://arxiv.org/abs/2006.16668
- Page: /llm-architectures/gshard/
- Metadata: /llm-architectures/gshard/metadata.json
