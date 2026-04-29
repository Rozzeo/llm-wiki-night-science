# Transformer Fine-Tuning

## Core Idea
Take a pretrained model (BERT, Longformer), adapt it to your specific task with your data. Much cheaper than training from scratch.

## Key Techniques
- **Full fine-tuning**: update all parameters (expensive)
- **LoRA/PEFT**: update small adapter layers (efficient)
- **Prompt tuning**: freeze model, learn soft prompts

## LoRA in Practice
```python
from peft import LoraConfig, get_peft_model
config = LoraConfig(r=16, lora_alpha=32, 
                    target_modules=["q_proj", "v_proj"])
```
Result: 19MB adapters instead of 3GB model updates.

## What I Learned
- Longformer > BERT for long documents (4096 vs 512 tokens)
- LoRA makes consumer GPU fine-tuning possible
- Learning rate matters more than epochs

## Results
Temporal classification: F1 0.65 → 0.80 with Longformer + LoRA

## Links
- [[temporal-text-classification]]
- [[rag-pipelines]]
