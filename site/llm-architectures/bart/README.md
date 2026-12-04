# BART (2019) — Meta

**Category:** Encoder-decoder · **Layers:** 12 · **Parameters:** 400M · **Context:** 1024 tokens

![BART architecture diagram](diagram.svg)

Denoising autoencoder for sequence-to-sequence pretraining, combining BERT-style and GPT-style objectives.

## Key points

- Flexible noising schemes (masking, deletion, permutation)
- Strong on summarization and translation
- Bidirectional encoder + autoregressive decoder

- Paper: https://arxiv.org/abs/1910.13461
- Page: /llm-architectures/bart/
- Metadata: /llm-architectures/bart/metadata.json
