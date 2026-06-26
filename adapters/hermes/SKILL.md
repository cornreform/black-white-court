---
name: court-core
description: Black & White Court — universal adversarial decision protocol. Activate when user asks for court/battle/analysis or when a high-stakes decision is needed.
---

# ⚖️ 黑白法庭 · Black & White Court

## When to Activate

Trigger court mode when:
1. User explicitly says "court", "法庭", "黑白", "battle", "adversarial"
2. A high-stakes decision is needed (deployment, code change, strategic choice)
3. The task involves hardware/electrical work (safety-critical)
4. The user asks for "second opinion" or "pros and cons"

## Modes

### Merged Mode (Default) — Single LLM Call
Load `prompts/court-merged.md`, fill placeholders, make one LLM call.

### Sequential Mode — Two Independent Calls + Synthesis
Load `prompts/court-sequential.md`, make 3 LLM calls (Devil → Angel → Court).

## Protocol

### Step 1: Prepare
```python
from protocol.scoring import interpret_gap, synthesize_verdict
```

### Step 2: Run Court
**Merged mode:**
```python
prompt = read_template("prompts/court-merged.md").format(
    user_input=user_message,
    context_section=f"\nContext: {context}\n" if context else "",
    language_instruction="Speak in Cantonese, Traditional Chinese."
)
```
→ One LLM call, parse `[DEVIL: X/10]`, `[ANGEL: X/10]`, `[GAP: X]`

**Sequential mode:**
```python
devil_prompt = read_template("prompts/devil-system.md").format(...)
angel_prompt = read_template("prompts/angel-system.md").format(...)
```
→ Two independent LLM calls, then synthesis

### Step 3: Report

Format output as:
```
⚖️ Court: {aligned/split/conflict} (gap {gap})
👿 Devil ({devil_score}/10): {devil_summary}
😇 Angel ({angel_score}/10): {angel_summary}
━━━ {verdict}
```

### Step 4: Execute
Court is advisory only — the main agent retains execution authority. The verdict guides but does not override.

## Configuration Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| mode | merged | merged or sequential |
| warn_threshold | 2 | Gap at which to show warning |
| primary_model | (inherit) | Model for court |
| angel_model | (same) | Separate model for Angel (optional) |
| devil_model | (same) | Separate model for Devil (optional) |
| language | auto | Output language |
