# Suno Prompt Generator: Focus & Flow Edition

A pragmatic, lightweight Python script for generating highly diverse, non-repetitive experimental electronic music prompts for Suno AI.

## The "Why"

This tool was built to solve a very specific problem: **finding the perfect background music for ADHD focus and deep creative work.**

When relying directly on standard LLMs to generate prompts (or doing it manually), you often end up in repetitive loops—getting the identical "lo-fi chill beats" or the same combination of "alien glitch" sounds every time. 

By using curated arrays of genre-specific phrasing, structural hints, production terminology, and tempo variations—handled by a randomized generation engine with combinatorial constraints—this script ensures each prompt asks for a uniquely textured soundscape. 

*No repetitive loops. No generic hallucinated buzzwords. Just highly specific, structured variance.*

It's designed for personal study or work beats, letting you batch out your focus tracks without overthinking the prompt engineering, so you can just get to work.

It was _absolutely_ written in a bout of ADHD-fueled procrastination, when i should have been studying Sociology.

## Features

*   **Curated Vocabularies:** Carefully built around experimental electronic sub-genres (IDM, glitch hop, leftfield bass, etc.), valid production terminology, and sound design techniques.
*   **Combinatorial Diversity:** Memory sets ensure you won't exhaust the same themes across a batch of prompts.
*   **Procedural Track Naming:** Includes a built-in, offline thematic name generator that effortlessly assembles sci-fi, geometric, and ambient-adjacent track titles alongside your prompts.
*   **Markdown Support:** Easily format prompt batches directly into Markdown suitable for copying over to notes.

## Usage

```bash
# Generate a single prompt
python suno_prompt_generator.py

# Generate a batch of 5 prompts
python suno_prompt_generator.py 5

# Generate 5 prompts formatted in Markdown
python suno_prompt_generator.py 5 --md
```

## About

Built out of a practical need for better, non-repetitive study/focus sessions. Feel free to clone the repo and tweak the category lists and word arrays to perfectly dial in your preferred style!

Find more of my projects over at [mipyip.com](https://mipyip.com).
