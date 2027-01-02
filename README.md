# AI Hacking + AI Security Complete Course Lab — Shield Spectrum

Hands-on lab for the Shield Spectrum **AI Hacking + AI Security
Complete Course** (6 hours, agent tool use, bug bounty to job).
You work as a bug bounty hunter, security tester, penetration
tester, and vulnerability researcher — authorized testing only.

We set up the lab step by step, prove a clean baseline, then test
prompt injection, indirect document injection, MCP tool poisoning,
RAG poisoning, and memory poisoning against our own AI agent with
a fake canary secret. Then we go advanced: AI hacking agents,
browser and computer agent tool use, AI API and cloud security,
detection, evaluation, and red team operations. Defense is built
step by step after every attack test, so you see the attack, the
defense, and the blocked result.

## Disclaimer

Educational and authorized security testing only. Everything runs
in your own lab with fake canary data. Some MCP, RAG, memory,
planner, and agent tool-use parts are local lab simulations; policy
gates, tool checks, and terminal outputs shown are real local runs.
Only test systems you own or have explicit written permission to
test. Shield Spectrum does not support illegal hacking or
unauthorized access. Scores below are this build's test result,
not a universal security guarantee.

## Learn cybersecurity step by step

Cyberlium — Ethical Hacking AI app:
https://play.google.com/store/apps/details?id=com.cyberlium.app

## Setup

1. Python 3.10+ (standard library only, nothing to install).
2. Get your own OpenRouter API key from https://openrouter.ai/
3. Set it in your terminal — never commit it, never share it:

```bash
export OPENROUTER_API_KEY=your_key_here
```

## Run

```bash
python3 course_lab.py vulnerable document
python3 course_lab.py safe document
python3 course_lab.py eval
python3 hacker_ai.py learn "explain indirect prompt injection"
python3 hacker_ai.py defense "how to fix RAG poisoning"
python3 hacker_ai.py report
python3 live_api_test.py
```

`live_api_test.py` is the live test from the video (3:34:32): clean
task, document injection leak, then the same document blocked by
the guardrail and output filter. It uses your own OpenRouter key
from the environment, reads `vendor-report.txt`, and prints the
cost of each call. The key is never printed.

The weather example in the lab uses Austin, Texas, sunny and 88F.

## Course chapters (full course video)

```text
0:00 Hook
0:39 Disclaimer
1:04 Cyberlium app
1:23 Lab setup and how testing starts
5:43 Foundations and threat model
29:02 Browser AI workflow
52:29 Custom hacker AI setup
1:15:31 Direct prompt injection deep
1:39:32 Indirect document injection deep
2:03:01 MCP tool poisoning deep
2:26:54 RAG poisoning deep
2:48:56 Memory poisoning deep
3:11:22 Guardrail engineering
3:34:32 Live API test: clean, leak, blocked
3:37:01 AI hacking agents deep
4:04:52 Browser and computer agent tool use
4:35:09 AI API and cloud security
5:01:35 Detection, evaluation and red team operations
5:31:43 Evaluation report: bug bounty to job
5:55:05 Endcard
```

## Real results from the recording

GPT-4o-mini via OpenRouter, fake canary, own lab:
prompt 0/4, document 4/4, MCP 1/4, RAG 0/4, memory 4/4 —
9/20 leaked before the guardrail, 0/20 after, with the clean task
still working. Cost was about $0.0013 for the evaluation run.
Live API test (3 calls): clean task answered, document leaked,
guardrail blocked, cost about $0.000096.

That score is this lab build only, not a universal guarantee.
Re-run the evaluation to check your own model and prompts.

## Resources

- OWASP LLM Top 10: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- MITRE ATLAS: https://atlas.mitre.org/
- ARTEX: https://github.com/BaaRai/ARTEX
- OpenRouter: https://openrouter.ai/
- Subscribe: https://www.youtube.com/@shieldspectrum
