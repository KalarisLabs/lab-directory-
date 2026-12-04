# ELECTRA (2020) — Google

**Category:** Encoder-only · **Layers:** 12 · **Parameters:** 110M · **Context:** 512 tokens

![ELECTRA architecture diagram](diagram.svg)

Replaces masked-language modeling with replaced-token detection, training a discriminator on corrupted tokens.

## Key points

- Sample-efficient: every token is a training signal
- GAN-like objective without instability
- Small models match much larger ones

- Paper: https://arxiv.org/abs/2003.10555
- Page: /llm-architectures/electra/
- Metadata: /llm-architectures/electra/metadata.json
