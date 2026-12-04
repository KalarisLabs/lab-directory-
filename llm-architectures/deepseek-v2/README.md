# DeepSeek-V2 (2024) — DeepSeek

**Category:** Mixture-of-Experts · **Layers:** 60 · **Parameters:** 236B total / 21B active · **Context:** 128000 tokens

![DeepSeek-V2 architecture diagram](diagram.svg)

MoE model introducing Multi-head Latent Attention for KV-cache compression plus deep expert specialization.

## Key points

- MLA: compressed latent KV cache
- Fine-grained experts with shared experts
- 128K context

- Paper: https://arxiv.org/abs/2405.04434
- Page: /llm-architectures/deepseek-v2/
- Metadata: /llm-architectures/deepseek-v2/metadata.json
