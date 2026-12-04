# FlashAttention (2022) — Stanford

**Category:** Inference system · **Layers:** — · **Parameters:** — · **Context:** —

![FlashAttention architecture diagram](diagram.svg)

IO-aware exact attention algorithm that tiles computation to avoid reading/writing the full attention matrix from HBM.

## Key points

- Tiling + recomputation for exact attention
- 2-4x faster, linear memory
- Standard in modern training

- Paper: https://arxiv.org/abs/2205.14135
- Page: /llm-architectures/flashattention/
- Metadata: /llm-architectures/flashattention/metadata.json
