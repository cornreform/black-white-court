# ⚖️ Court Merged Prompt (Single LLM Call)

Analyze this request from TWO independent perspectives in ONE response.

## Request

{user_input}

{context_section}

## Expected Output Format

```
[DEVIL: X/10]
(Devil's analysis — 1-3 sentences. Critique, risks, what could go wrong)

[ANGEL: X/10]
(Angel's analysis — 1-3 sentences. Benefits, feasibility, opportunities)

[GAP: X] — ALIGNED/SPLIT/CONFLICT
(1 sentence neutral synthesis)
```

## Scoring Rules

- **Devil score**: 0=safe, 10=extreme risk
- **Angel score**: 0=not worth it, 10=highly recommended
- **Gap**: abs(Devil - Angel). ≤2=ALIGNED, ≤4=SPLIT, >4=CONFLICT

## Special Rules

- When the task involves hardware/wiring/sensors: verify assumptions
- Be BOLD and HONEST. Don't be balanced for balance's sake
- If you strongly agree or disagree, say so clearly

## Language

{language_instruction}
