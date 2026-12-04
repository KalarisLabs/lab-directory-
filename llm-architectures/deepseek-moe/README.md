# DeepSeekMoE (2024) — DeepSeek

**Category:** Mixture-of-Experts · **Layers:** 28 · **Parameters:** 16B total / 2.8B active · **Context:** 4096 tokens

![DeepSeekMoE architecture diagram](diagram.svg)

Fine-grained MoE with shared isolated experts to capture common knowledge and reduce redundancy.

## Key points

- Shared + routed expert split
- 2.8B active of 16B total
- Better than 2.8B dense at same compute

- Paper: https://arxiv.org/abs/2401.06066
- Page: /llm-architectures/deepseek-moe/
- Metadata: /llm-architectures/deepseek-moe/metadata.json
