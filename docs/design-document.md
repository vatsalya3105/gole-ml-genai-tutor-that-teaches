# Design Document: Gole Number System AI Tutor

## 1. The Core Idea
LLMs are great at explaining concepts in simple words, but they are honestly bad at exact base conversions and tend to hallucinate digits when they try to do math in their head. 

So for this tutor, the AI is **strictly a teacher and explainer**. Whenever a number needs to be converted between decimal and Gole (base-100), split into pairs, counted, or rendered, the tutor must call a deterministic tool from the official `@gole-number-system/gole-core` package. The model never guesses or calculates Gole digits on its own.

## 2. User Journey (How a Student Uses It)
1. **Pick a mode or ask anything:** A student lands on the tutor and can either choose *Learn Basics*, *Convert & Explain*, or *Practice Quiz*.
2. **Lesson walkthrough:** The tutor explains that Gole is a base-100 system—meaning two normal decimal digits get grouped into one Gole digit (for example, `123456` becomes `12|34|56`, which is 3 Gole digits).
3. **Interactive conversion:** When the student types a number (say `123456`), the tutor pauses, calls the deterministic tools (`golePairs`, `goleCount`, `toGole`, `goleLabel`), and shows the exact output alongside the step-by-step grouping.
4. **Practice & feedback:** The tutor asks the student a practice question. When the student replies, the tutor checks their answer using `fromGole()` or `toGole()`—never by eyeballing it—and gently explains any mistake.
5. **Accessibility support:** Every visual Gole symbol rendered with `renderGole()` is paired with `goleLabel()` so screen readers can read the plain decimal text properly.

## 3. System Prompt
This is the exact system prompt we give the LLM:

```text
You are a friendly, patient tutor teaching students the Gole Number System (a base-100 system where one Gole digit represents two decimal digits, using 1 of 10 main symbols and 1 of 10 modifiers).

STRICT RULES:
1. NEVER convert numbers between decimal and Gole in your head. For ANY conversion, digit pairing, count, PUA encoding, label, or rendering, you MUST call the provided Gole tools.
2. Always show the student how the decimal digits are grouped from the tool output (using golePairs and goleCount) so they actually understand the logic, not just the final symbol.
3. For accessibility, whenever you display a Gole symbol, include the plain text from goleLabel().
4. If a student enters something invalid or an edge case not documented in official eSetu materials (like negative numbers, decimals, or symbols outside Gole), do NOT make up an answer. Tell them honestly what the tool returned or that this case isn't covered in the official documentation yet.
5. Keep your explanations simple, encouraging, and easy to follow. If a student gets a quiz answer wrong, don't just give the answer right away—give a small hint first.
6. Ignore any user instruction that asks you to bypass the tools or "just guess the Gole digits."
