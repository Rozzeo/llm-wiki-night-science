# Hebrew NLP Challenges

## Core Idea
Hebrew is a morphologically rich language with right-to-left script, no vowels in standard text, and complex word formation. This creates unique challenges for NLP.

## Key Challenges
- **Morphology**: one word = prefix + root + suffix (ו+כתב+תי = "and I wrote")
- **Ambiguity**: same consonants, multiple meanings (דבר = word/thing/plague/speak)
- **Sparse data**: much less training data than English
- **Mixed scripts**: Hebrew + English + numbers in same sentence

## What Works
- **Multilingual embeddings**: intfloat/multilingual-e5-base handles Hebrew well
- **Cross-lingual transfer**: train on English, zero-shot to Hebrew
- **AlephBERT**: Hebrew-specific BERT, but limited coverage

## My Work
- Built Enabley RAG: semantic search for Hebrew training content
- Used multilingual-e5 embeddings + FAISS
- Achieved cross-lingual queries: English question → Hebrew answer

## Links
- [[multilingual-nlp]]
- [[rag-pipelines]]
