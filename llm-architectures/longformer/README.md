# Longformer (2020) — Stanford/AllenAI

**Category:** Encoder-only · **Layers:** 12 · **Parameters:** 149M · **Context:** 4096 tokens

![Longformer architecture diagram](diagram.svg)

Replaces full self-attention with a sliding-window plus global attention pattern to scale linearly in sequence length.

## Key points

- Local windowed attention + task-specific global tokens
- Linear complexity in sequence length
- Handles long documents

- Paper: https://arxiv.org/abs/2004.05150
- Page: /llm-architectures/longformer/
- Metadata: /llm-architectures/longformer/metadata.json
