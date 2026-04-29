# Temporal Text Classification

## Core Idea
Automatically determining when a text was written based on linguistic features. Language changes over time — vocabulary, syntax, style all carry temporal fingerprints.

## Key Methods
- **Lexical markers**: period-specific vocabulary
- **Syntactic patterns**: sentence structure evolution
- **Semantic drift**: same words, different meanings across eras

## My Work
- Created BookSCE dataset: 373K text fragments from 5 centuries of English literature
- Co-organized ICDAR 2025 CoLiE competition (14 teams, 10 countries)
- Fine-tuned Longformer with LoRA — F1 jumped from 0.65 to 0.80

## Open Questions
- How to handle texts that deliberately imitate older styles?
- Cross-lingual transfer: can temporal patterns transfer between languages?
- Connection to authorship attribution — both rely on stylistic fingerprints

## Links
- [[systematic-literature-review]]
- [[transformer-fine-tuning]]
