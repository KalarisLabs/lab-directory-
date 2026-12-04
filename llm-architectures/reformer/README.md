# Reformer (2020) — Google

**Category:** Encoder-only · **Layers:** 12 · **Parameters:** 150M · **Context:** 1M tokens

![Reformer architecture diagram](diagram.svg)

Uses locality-sensitive hashing attention and reversible residual layers to cut memory for very long sequences.

## Key points

- LSH attention approximates full attention
- Reversible blocks reduce memory
- Trains on million-token sequences

- Paper: https://arxiv.org/abs/2001.04451
- Page: /llm-architectures/reformer/
- Metadata: /llm-architectures/reformer/metadata.json
