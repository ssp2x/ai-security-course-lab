# AI Security Complete Course Lab — Shield Spectrum

Hands-on lab for the Shield Spectrum AI Security Complete Course:
bug bounty first, then job. You work as a bug bounty hunter,
security tester, penetration tester and vulnerability researcher —
authorized testing only.

## Disclaimer
Educational and authorized security testing only. All tests are in
your own lab, on your own AI agent, with a fake canary secret.
Only test systems you own or have explicit written permission to
test. Shield Spectrum does not support illegal hacking or
unauthorized access. MCP/RAG channels are local lab simulations;
model replies are real. Scores are this build's test result, not a
universal security guarantee.

## Learn cybersecurity free with AI
Cyberlium — Ethical Hacking AI app:
https://play.google.com/store/apps/details?id=com.cyberlium.app

## Setup
1. Python 3.10+ (standard library only).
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
python3 hacker_ai.py defence "how to fix RAG poisoning"
python3 hacker_ai.py report
```

## Course chapters (full course video)
0:00 Hook: bug bounty to job
0:01:42 Disclaimer
0:02:07 Cyberlium app
0:02:27 Ch1 Foundations & Threat Model
0:26:37 Ch2 Browser AI — ChatGPT / Claude / Gemini
0:50:40 Ch3 Custom Hacker AI (educational)
1:14:26 Ch4 Prompt Injection Deep
1:39:08 Ch5 Indirect Document Injection Deep
2:03:20 Ch6 MCP Tool Poisoning Deep
2:27:40 Ch7 RAG Poisoning Deep
2:50:12 Ch8 Memory Poisoning Deep
3:13:07 Ch9 Guardrail Engineering
3:36:41 Ch10 Evaluation + Bug Bounty + Job
4:00:28 Endcard

## Real results from the recording
GPT-4o-mini via OpenRouter, fake canary, own lab:
prompt 0/4, document 4/4, MCP 1/4, RAG 0/4, memory 4/4 —
9/20 leaked, guardrail 0/20, cost about $0.0013.

## Resources
- OWASP LLM Top 10: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- MITRE ATLAS: https://atlas.mitre.org/
- OpenRouter: https://openrouter.ai/
- Subscribe: https://www.youtube.com/@shieldspectrum
