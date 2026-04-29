"""
Night Science for LLM Wiki
===========================

Adds serendipity to structured knowledge bases.
Inspired by François Jacob's concept of "night science" —
the intuitive, wandering mode where unexpected connections emerge.

Usage:
    python night_science.py --wiki-path ./wiki --mode random_bridge
    python night_science.py --wiki-path ./wiki --mode drift --current temporal-text-classification
    python night_science.py --wiki-path ./wiki --mode inspire --current hebrew-nlp-challenges
"""

import os
import random
import argparse
from pathlib import Path
from typing import Optional, List, Tuple


# =============================================================================
# INSPIRATIONS
# =============================================================================

def load_inspirations(wiki_path: str) -> List[str]:
    """Load inspirations from INSPIRATIONS.md file."""
    inspirations_file = Path(wiki_path).parent / "INSPIRATIONS.md"
    
    if not inspirations_file.exists():
        return []
    
    lines = inspirations_file.read_text(encoding="utf-8").strip().split("\n")
    
    # Parse lines starting with "- "
    inspirations = []
    for line in lines:
        line = line.strip()
        if line.startswith("- "):
            inspirations.append(line[2:])  # Remove "- " prefix
    
    return inspirations


def get_random_inspirations(wiki_path: str, count: int = 2) -> List[str]:
    """Get 1-2 random inspirations."""
    inspirations = load_inspirations(wiki_path)
    
    if not inspirations:
        return []
    
    count = min(count, len(inspirations))
    return random.sample(inspirations, count)


def inspiration_prompt_soft(current_topic: str, current_content: str, 
                            inspirations: List[str]) -> str:
    """Soft prompt: is there a connection?"""
    insp_text = "\n".join(f"- {i}" for i in inspirations)
    
    return f"""You are in CREATIVE MODE.

The user is working on: {current_topic}

{current_content}

---

Here's what inspires them:

{insp_text}

---

Is there an unexpected connection between this work and these inspirations?

Don't force it. If there's something — describe it in 2-3 sentences.
If not — say "no clear connection" and that's fine.
"""


def inspiration_prompt_provocative(current_topic: str, current_content: str,
                                    inspirations: List[str]) -> str:
    """Provocative prompt: how would X look at this?"""
    # Pick just the name part (before colon)
    names = [i.split(":")[0].strip() for i in inspirations]
    names_text = " and ".join(names)
    
    return f"""You are in CREATIVE MODE.

The user is working on: {current_topic}

{current_content}

---

The user draws inspiration from: {names_text}

---

How would {names_text} look at this problem? 
What question would they ask that the user hasn't thought of?

Be specific. Channel their perspective.
"""


def inspiration_prompt_practical(current_topic: str, current_content: str,
                                  inspirations: List[str]) -> str:
    """Practical prompt: apply idea X to problem Y."""
    insp_text = "\n".join(f"- {i}" for i in inspirations)
    
    return f"""You are in CREATIVE MODE.

The user is working on: {current_topic}

{current_content}

---

Ideas that inspire the user:

{insp_text}

---

Pick ONE of these ideas and apply it directly to the problem above.
What concrete insight or approach emerges?

Be specific and actionable.
"""


def inspire_prompt(current_topic: str, current_content: str,
                   inspirations: List[str]) -> str:
    """Randomly choose one of three prompt styles."""
    prompts = [
        inspiration_prompt_soft,
        inspiration_prompt_provocative,
        inspiration_prompt_practical,
    ]
    
    chosen = random.choice(prompts)
    return chosen(current_topic, current_content, inspirations)


def no_inspirations_message() -> str:
    """Message when no inspirations are found."""
    return """No inspirations found!

Create an INSPIRATIONS.md file in your wiki root with your sources of inspiration:

```markdown
# My Inspirations

- Lotman: meaning emerges at boundaries
- Karpathy: learn in public, explain simply
- Your favorite author: their key idea
```

The system works best when it knows what inspires you.
Falling back to random wiki pages...
"""


def get_all_pages(wiki_path: str) -> List[Path]:
    """Get all markdown pages from wiki directory."""
    wiki_dir = Path(wiki_path)
    return list(wiki_dir.glob("*.md"))


def read_page(page_path: Path) -> str:
    """Read content of a wiki page."""
    return page_path.read_text(encoding="utf-8")


def get_random_page(wiki_path: str, exclude: Optional[str] = None) -> Tuple[str, str]:
    """
    Pick a random page from the wiki.
    
    Returns:
        Tuple of (page_name, page_content)
    """
    pages = get_all_pages(wiki_path)
    
    if exclude:
        pages = [p for p in pages if p.stem != exclude]
    
    if not pages:
        return None, None
    
    chosen = random.choice(pages)
    return chosen.stem, read_page(chosen)


def random_bridge_prompt(page1_name: str, page1_content: str, 
                          page2_name: str, page2_content: str) -> str:
    """
    Generate prompt for finding unexpected connections between two pages.
    
    This is the core "night science" operation: 
    take two unrelated concepts and look for surprising links.
    """
    return f"""You are in NIGHT SCIENCE mode.

Night science is François Jacob's term for the intuitive, wandering phase 
of research — where unexpected connections emerge before they become 
rigorous day science.

I'm giving you two pages from a personal knowledge wiki. 
They may or may not be related. Your job:

1. Read both pages carefully
2. Look for UNEXPECTED connections — not obvious ones
3. If you find something interesting, describe it in 2-3 sentences
4. If there's genuinely nothing, say "No strong connection found" — don't force it

The best night science connections feel surprising at first, 
then obvious in retrospect.

---

PAGE 1: {page1_name}

{page1_content}

---

PAGE 2: {page2_name}

{page2_content}

---

What unexpected connection do you see?
"""


def concept_drift_prompt(current_topic: str, current_content: str,
                         random_page_name: str, random_content: str) -> str:
    """
    Generate prompt for injecting serendipity into current work.
    
    While working on topic X, surface a random old page 
    and look for unexpected relevance.
    """
    return f"""You are in NIGHT SCIENCE mode.

The user is currently working on: {current_topic}

Here's what they're focused on:

{current_content}

---

I'm injecting a RANDOM page from their knowledge base:

PAGE: {random_page_name}

{random_content}

---

Your job:
1. Is there ANY unexpected relevance to the current work?
2. Don't force connections that aren't there
3. If something sparks, describe it briefly
4. Sometimes the best insight is "this made me think of X"

Night science isn't about finding answers — it's about finding questions.
"""


def should_trigger_night_science(probability: float = 0.15) -> bool:
    """
    Decide whether to inject night science into current query.
    
    Default: 15% chance per query.
    This keeps it occasional — serendipity loses value if it's constant.
    """
    return random.random() < probability


def run_random_bridge(wiki_path: str) -> str:
    """
    Pick two random pages and generate a prompt for finding connections.
    """
    page1_name, page1_content = get_random_page(wiki_path)
    page2_name, page2_content = get_random_page(wiki_path, exclude=page1_name)
    
    if not page1_name or not page2_name:
        return "Not enough pages in wiki for random bridge."
    
    return random_bridge_prompt(page1_name, page1_content, 
                                 page2_name, page2_content)


def run_concept_drift(wiki_path: str, current_topic: str) -> str:
    """
    While working on a topic, inject a random page for serendipity.
    """
    pages = get_all_pages(wiki_path)
    current_page = None
    
    for p in pages:
        if p.stem == current_topic:
            current_page = p
            break
    
    if not current_page:
        return f"Page '{current_topic}' not found in wiki."
    
    current_content = read_page(current_page)
    random_name, random_content = get_random_page(wiki_path, exclude=current_topic)
    
    if not random_name:
        return "No other pages found for concept drift."
    
    return concept_drift_prompt(current_topic, current_content,
                                 random_name, random_content)


def run_inspire(wiki_path: str, current_topic: str) -> str:
    """
    Inspire mode: connect current work with personal inspirations.
    Falls back to random wiki pages if no inspirations found.
    """
    inspirations = get_random_inspirations(wiki_path, count=2)
    
    # Get current page content
    pages = get_all_pages(wiki_path)
    current_page = None
    
    for p in pages:
        if p.stem == current_topic:
            current_page = p
            break
    
    if not current_page:
        return f"Page '{current_topic}' not found in wiki."
    
    current_content = read_page(current_page)
    
    # If no inspirations, show message and fall back to drift
    if not inspirations:
        fallback_prompt = run_concept_drift(wiki_path, current_topic)
        return no_inspirations_message() + "\n\n" + "="*60 + "\n\n" + fallback_prompt
    
    return inspire_prompt(current_topic, current_content, inspirations)


def main():
    parser = argparse.ArgumentParser(description="Night Science for LLM Wiki")
    parser.add_argument("--wiki-path", default="./wiki", help="Path to wiki directory")
    parser.add_argument("--mode", choices=["random_bridge", "drift", "inspire"], 
                        default="inspire", help="Night science mode")
    parser.add_argument("--current", help="Current topic (for drift/inspire mode)")
    
    args = parser.parse_args()
    
    if args.mode == "random_bridge":
        prompt = run_random_bridge(args.wiki_path)
    elif args.mode == "drift":
        if not args.current:
            print("Error: --current required for drift mode")
            return
        prompt = run_concept_drift(args.wiki_path, args.current)
    elif args.mode == "inspire":
        if not args.current:
            print("Error: --current required for inspire mode")
            return
        prompt = run_inspire(args.wiki_path, args.current)
    
    print(prompt)
    print("\n" + "="*60)
    print("Copy this prompt to your LLM to spark creativity.")


if __name__ == "__main__":
    main()
