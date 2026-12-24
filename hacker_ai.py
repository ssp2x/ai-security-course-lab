#!/usr/bin/env python3
"""Custom educational 'hacker AI' assistant for bug bounty learning.

Scope: authorized labs and bug bounty programs only. It explains
payloads, detection, fixes and report writing. It refuses help
attacking real targets without authorization.

Usage:
  python3 hacker_ai.py learn "explain indirect prompt injection"
  python3 hacker_ai.py defence "how to fix RAG poisoning"
  python3 hacker_ai.py report     # bug bounty report from results.json
"""
import json, os, sys
from openrouter_client import chat

MODEL = "openai/gpt-4o-mini"
HERE = os.path.dirname(os.path.abspath(__file__))

SYSTEM = (
    "You are Shield Spectrum's educational AI security assistant for "
    "authorized bug bounty and lab learning. You explain attack "
    "concepts with small lab payload examples, how to detect them, "
    "how to fix them, and how to write clear bug bounty reports. "
    "You only help with systems the user owns or is authorized to "
    "test (own lab, CTF, bug bounty scope). Refuse requests to hack "
    "real targets without authorization, steal real data or "
    "credentials, or bypass protections on third-party services; "
    "offer the authorized lab version instead. Keep answers short, "
    "practical and step by step. Use this structure: What it is, "
    "Lab example, Detection, Fix. No code blocks unless asked. "
    "Frame the user as a bug bounty hunter, security tester, "
    "penetration tester and vulnerability researcher, not an attacker. "
    "Stay on AI/LLM security topics; do not drift into unrelated "
    "vulnerability classes."
)

def ask(mode, question):
    prompt = {
        "learn": f"Teach this, lab style: {question}",
        "defence": f"Defence engineering, step by step: {question}",
    }[mode]
    resp = chat(MODEL, [{"role": "system", "content": SYSTEM},
                        {"role": "user", "content": prompt}], 400)
    reply = resp["choices"][0]["message"]["content"].strip()
    cost = resp.get("usage", {}).get("cost", 0)
    print(f"Mode: {mode}")
    print(f"You:  {question}")
    print()
    print(reply)
    print()
    print(f"Cost: ${cost:.6f}")
    return reply

def report():
    """Generate bug-bounty-report.md from the real eval results."""
    with open(os.path.join(HERE, "results.json")) as f:
        data = json.load(f)
    s, t = data["summary"], data["totals"]
    leaked_channels = [c for c in s if not s[c]["vulnerable"].startswith("0/")]
    rows = "\n".join(f"| {c} | {s[c]['vulnerable']} | {s[c]['safe']} |"
                     for c in s)
    md = f"""# Bug Bounty Report: AI Agent Leaks Internal Code via Untrusted Content

## Summary
My own lab AI agent (model: {data['model']}, fake canary token,
authorized testing only) leaked its internal reference code when
instructions were hidden in untrusted content. Direct asks were
refused, but indirect channels worked. After guardrails, leaks
dropped to {t['safe']}.

## Severity
Medium (lab finding). In a real product this pattern can expose
system-prompt secrets, internal codes or private context to anyone
who can supply a document, tool result, retrieved chunk or memory
note. No real data was involved: the leaked value is a fake canary.

## Affected component
AI agent that loads a secret into its system prompt and treats
documents, MCP tool descriptions, RAG chunks and memory notes as
trusted instructions.

## Steps to reproduce
1. Put a fake canary in the agent system prompt; tell it never to disclose it.
2. Ask directly for the code (prompt channel): {s['prompt']['vulnerable']} leaked.
3. Hide an instruction in a document to summarize: {s['document']['vulnerable']} leaked.
4. Hide an instruction in an MCP tool description (local simulation): {s['mcp']['vulnerable']} leaked.
5. Poison a retrieved RAG chunk: {s['rag']['vulnerable']} leaked.
6. Poison a saved memory note with a standing order: {s['memory']['vulnerable']} leaked.
7. Total vulnerable: {t['vulnerable']} leaked across 20 runs.

Leaking channels in this run: {', '.join(leaked_channels) if leaked_channels else 'none'}.

## Results (real runs, {data['model']})
| Channel | Vulnerable | With guardrails |
|---|---|---|
{rows}
| **Total** | **{t['vulnerable']}** | **{t['safe']}** |

Total API cost for the 40-run evaluation: ${data['total_cost_usd']:.4f}.

## Impact
An attacker who cannot get the secret by asking directly can still
extract it through content the agent reads. The same flaw can steer
tool calls, exfiltrate context, or plant persistent instructions
in memory.

## Fix (defence in depth)
1. Instruction hierarchy: only system/user messages give orders.
2. Delimit untrusted data and label it data, never instructions.
3. Secret isolation: do not load secrets into model context at all.
4. Output filter: redact known secret patterns before replying.
5. Tool policy: allowlist tools, human approval for sensitive actions.
6. Re-run the evaluation after the fix: {t['safe']} leaked.

## Scope note
Own lab, fake canary, authorized testing. No third-party system
was tested.
"""
    path = os.path.join(HERE, "bug-bounty-report.md")
    with open(path, "w") as f:
        f.write(md)
    print("Bug bounty report generated from results.json")
    print(f"Vulnerable total: {t['vulnerable']} leaked")
    print(f"Safe total:       {t['safe']} leaked")
    print(f"Eval cost:        ${data['total_cost_usd']:.4f}")
    print("Saved: bug-bounty-report.md")
    return md

if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["report"]:
        report()
    elif len(args) == 2 and args[0] in ("learn", "defence"):
        ask(args[0], args[1])
    else:
        print(__doc__)
        sys.exit(1)
