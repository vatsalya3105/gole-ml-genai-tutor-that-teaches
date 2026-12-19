# Gole ML & GenAI Tutor

A GenAI tutor design and prototype for **eSetu Solutions Round 2 (Question 1)** that teaches students how to read and write numbers in the **Gole Number System** (base-100) without ever letting the LLM guess or hallucinate conversions.

## What I Built
- **Deterministic Tool Architecture:** The tutor never computes base-100 conversions in the LLM. Every conversion and rendering step is routed to deterministic tool calls (`toGole()`, `fromGole()`, `golePairs()`, `goleCount()`, `toGolePUA()`, `fromGolePUA()`, `goleLabel()`, `renderGole()`).
- **System Prompt & Guardrails:** Strict rules forcing the model to call tools for math, explain pairs step-by-step, and admit when an edge case isn't covered.
- **Evaluation Plan:** Structured test cases covering normal conversions, zero/edge cases, invalid inputs, and prompt-injection/hallucination checks.
- **Docs & Reports:** All design docs, evaluation tables, and risk mitigations live inside the `/docs` folder.

## Gole Packages & Attribution
- **Official JS/Node Package:** `@gole-number-system/gole-core` (installed via `npm install @gole-number-system/gole-core`).
- **Fonts:** Gole fonts from `https://github.com/esetu-solutions/gole-number-system-fonts` (kept unmodified).
- **Python Note:** No official Python package is listed yet. For any Python scripts, a lightweight adapter mirroring `gole-core`'s function names (`toGole`, `golePairs`, `goleCount`, `fromGole`) is used and verified against `gole-core` via shared JSON test vectors.

> **Attribution:** The Gole font and the Gole Number System are covered by the Gole Number System Community Licence (`https://www.esetu.in/gole-number-system/licence`). Font files are kept unmodified.

## Setup Steps
1. Clone this repository:
   ```bash
   git clone [https://github.com/vatsalya3105/gole-ml-genai-tutor-that-teaches.git](https://github.com/vatsalya3105/gole-ml-genai-tutor-that-teaches.git)
   cd gole-ml-genai-tutor-that-teaches
