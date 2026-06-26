#!/usr/bin/env python3
"""
黑白法庭 · CLI 獨立工具

Platform-agnostic adversarial court CLI. Works with any OpenAI-compatible API.
Usage:
    python court.py --prompt "Should I deploy this?" --mode merged
    python court.py --prompt "Is this code safe?" --mode sequential
    python court.py --file input.txt --mode merged
"""
import argparse, os, re, json, sys
from pathlib import Path

def call_llm(system: str, user: str, model: str = "", api_key: str = "", base_url: str = "") -> dict:
    """Generic LLM call — works with OpenAI, any compatible API."""
    import httpx
    
    api_key = api_key or os.environ.get("OPENAI_API_KEY") or os.environ.get("XAI_API_KEY") or ""
    base_url = base_url or os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
    model = model or os.environ.get("COURT_MODEL", "gpt-4o-mini")
    
    resp = httpx.post(
        f"{base_url.rstrip('/')}/chat/completions",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": 0.7,
        },
        timeout=60,
    )
    resp.raise_for_status()
    data = resp.json()
    content = data["choices"][0]["message"]["content"]
    usage = data.get("usage", {})
    return {
        "content": content,
        "tokens_in": usage.get("prompt_tokens", 0),
        "tokens_out": usage.get("completion_tokens", 0),
    }

def court_merged(user_input: str, context: str = "", language: str = "en") -> dict:
    """Single LLM call — both voices in one response."""
    lang_instr = {
        "en": "Respond in English.",
        "zh": "Speak in Traditional Chinese (Cantonese).",
        "zh-cn": "Speak in Simplified Chinese.",
    }.get(language, "Respond in English.")
    
    prompt = f"""Analyze this request from TWO independent perspectives in ONE response:

User request: {user_input}
{f"Context: {context}" if context else ""}

Respond in this EXACT format:

[DEVIL: X/10]
(1-3 sentences — critique, risks, what could go wrong)

[ANGEL: X/10]
(1-3 sentences — benefits, feasibility, opportunities)

[GAP: X] — ALIGNED/SPLIT/CONFLICT
(1 sentence synthesis)

Rules:
- Devil score: 0=safe, 10=extreme risk
- Angel score: 0=not worth it, 10=highly recommended
- Gap: abs(Devil - Angel). ≤2=ALIGNED, ≤4=SPLIT, >4=CONFLICT
- Be BOLD and HONEST. Don't be balanced for balance's sake.
{lang_instr}"""
    
    result = call_llm("You are a neutral court moderator.", prompt)
    text = result["content"]
    
    d = re.search(r"\[DEVIL:\s*([\d.]+)\s*/\s*10\]", text)
    a = re.search(r"\[ANGEL:\s*([\d.]+)\s*/\s*10\]", text)
    g = re.search(r"\[GAP:\s*([\d.]+)\]\s*—\s*(\w+)", text)
    
    devil_score = float(d.group(1)) if d else 5.0
    angel_score = float(a.group(1)) if a else 5.0
    gap = float(g.group(1)) if g else abs(devil_score - angel_score)
    agreement = g.group(2).lower() if g else ("aligned" if gap <= 2 else "split" if gap <= 4 else "conflict")
    
    return {
        "mode": "merged",
        "devil_score": devil_score,
        "angel_score": angel_score,
        "gap": gap,
        "agreement": agreement,
        "text": text,
        "tokens": result,
    }

def main():
    parser = argparse.ArgumentParser(description="黑白法庭 · CLI")
    parser.add_argument("--prompt", help="Input text to analyze")
    parser.add_argument("--file", help="Read input from file")
    parser.add_argument("--mode", default="merged", choices=["merged", "sequential"])
    parser.add_argument("--language", default="en", choices=["en", "zh", "zh-cn"])
    parser.add_argument("--model", help="Model to use")
    args = parser.parse_args()
    
    if args.file:
        user_input = Path(args.file).read_text()
    elif args.prompt:
        user_input = args.prompt
    else:
        user_input = sys.stdin.read().strip()
    
    if not user_input:
        print("Error: No input provided")
        sys.exit(1)
    
    result = court_merged(user_input, language=args.language)
    
    print(f"\n⚖️ Court: {result['agreement'].upper()} (gap {result['gap']})")
    print(f"👿 Devil: {result['devil_score']}/10")
    print(f"😇 Angel: {result['angel_score']}/10")
    print(f"\n{result['text']}")

if __name__ == "__main__":
    main()
