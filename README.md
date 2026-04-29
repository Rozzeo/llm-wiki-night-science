# LLM Wiki + Night Science

Adding creativity to structured knowledge bases.

Extends [Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) with serendipity and personal inspirations.

## The Problem

LLM Wiki compiles knowledge into structured, cross-referenced pages. Great for retrieval. But it's pure **day science** — logical, methodical, predictable.

François Jacob (Nobel 1965) described a different mode: **night science**. The wandering, intuitive phase where unexpected connections emerge.

> "Night science wanders blind. It hesitates, stumbles, recoils, sweats."

Most knowledge tools only support day science. This module adds night science.

## What It Does

Three modes:

### 1. Inspire (recommended)

Connect your current work with your personal inspirations.

```bash
python night_science.py --wiki-path ./wiki --mode inspire --current hebrew-nlp-challenges
```

Requires `INSPIRATIONS.md` — your personal list of people, ideas, sources that inspire you.

### 2. Random Bridge

Pick two random pages from your wiki. Look for unexpected connections.

```bash
python night_science.py --wiki-path ./wiki --mode random_bridge
```

### 3. Concept Drift

While working on topic X, inject a random old page for serendipity.

```bash
python night_science.py --wiki-path ./wiki --mode drift --current temporal-text-classification
```

## Personal Inspirations

Create `INSPIRATIONS.md` in your wiki root:

```markdown
# My Inspirations

- Lotman: meaning emerges at boundaries
- Karpathy: learn in public, explain simply
- Babel: beauty in darkness
```

The system picks 1-2 random inspirations and connects them to your current work using one of three prompt styles:

- **Soft**: "Is there a connection?"
- **Provocative**: "How would X look at this problem?"
- **Practical**: "Apply idea X to problem Y"

If no inspirations exist, the system asks you to add them — then falls back to random wiki pages.

## Installation

```bash
git clone https://github.com/Rozzeo/llm-wiki-night-science
cd llm-wiki-night-science
python night_science.py --wiki-path ./wiki --mode inspire --current temporal-text-classification
```

No dependencies. Just Python 3.7+.

## How It Works

1. You run the script
2. It generates a prompt
3. You copy the prompt to any LLM (Claude, GPT, local model)
4. The LLM finds unexpected connections

## Sample Wiki

The `wiki/` folder contains 7 example pages:

- `temporal-text-classification.md` — dating texts by linguistic features
- `lotman-semiosphere.md` — Yuri Lotman's semiotics
- `babel-sentiment-paradox.md` — when sentiment analysis fails
- `hebrew-nlp-challenges.md` — morphologically rich languages
- `rag-pipelines.md` — retrieval-augmented generation
- `transformer-fine-tuning.md` — LoRA/PEFT techniques
- `day-night-science.md` — François Jacob's modes of research

## Why This Matters

Knowledge compounds. But only if you make unexpected connections.

Most tools help you find what you're looking for. 
Night science helps you find what you weren't looking for — but needed.

## Credits

- [Andrej Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [François Jacob on night science](https://pmc.ncbi.nlm.nih.gov/articles/PMC6712672/)
- [agent-second-brain](https://github.com/smixs/agent-second-brain) — Archive tier random recall inspiration

## License

MIT
