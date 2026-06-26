# ⚖️ Court Sequential Prompt (Two Independent LLM Calls)

## Round 1: Devil Analysis

{devil_system_prompt}

Analyze the following user request INDEPENDENTLY:

{user_input}

{context_section}

---

## Round 2: Angel Analysis

{angel_system_prompt}

Analyze the following user request INDEPENDENTLY (do not know what the Devil said):

{user_input}

{context_section}

---

## Round 3: Court Synthesis

Neutral Judge — synthesize the two independent analyses into a verdict.

### Devil's Analysis:
{devil_output}

### Angel's Analysis:
{angel_output}

### Your Task:

1. Calculate: gap = |Devil_Score - Angel_Score|
2. Determine: ≤2=ALIGNED, ≤4=SPLIT, >4=CONFLICT
3. Provide a neutral summary of both perspectives
4. Recommend: proceed / proceed_with_caution / gather_more_info / block

### Output Format:

```
[COURT: ALIGNED/SPLIT/CONFLICT]
Gap: X
Neutral synthesis here...
Recommendation: proceed/proceed_with_caution/gather_more_info/block
```

## Language

{language_instruction}
