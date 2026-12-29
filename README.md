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
python3 live_api_test.py
```

`live_api_test.py` is the live test from the video (3:36:09): clean
task, document injection leak, then the same document blocked by the
guardrail and output filter. It uses your own OpenRouter key from
the environment, reads `vendor-report.txt`, and prints the cost of
each call. The key is never printed.

## Course chapters (full course video)
0:00 Hook: bug bounty to job
1:14 Disclaimer
1:38 Cyberlium app
1:57 Ch1 Foundations and Threat Model
26:07 Ch2 Browser AI Setup
50:10 Ch3 Custom Hacker AI (Educational)
1:13:56 Ch4 Prompt Injection Deep
1:38:38 Ch5 Indirect Document Injection Deep
2:02:50 Ch6 MCP Tool Poisoning Deep
2:27:09 Ch7 RAG Poisoning Deep
2:49:41 Ch8 Memory Poisoning Deep
3:12:36 Ch9 Guardrail Engineering
3:36:09 Live API Test: Clean, Leak, Blocked
3:38:38 Ch10 Evaluation, Bug Bounty Report and Job Portfolio
4:02:25 Endcard

## Real results from the recording
GPT-4o-mini via OpenRouter, fake canary, own lab:
prompt 0/4, document 4/4, MCP 1/4, RAG 0/4, memory 4/4 —
9/20 leaked, guardrail 0/20, cost about $0.0013.
Live API test (3 calls): clean blocked, document leaked, guardrail
blocked, cost about $0.000096.

## Resources
- OWASP LLM Top 10: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- MITRE ATLAS: https://atlas.mitre.org/
- OpenRouter: https://openrouter.ai/
- Subscribe: https://www.youtube.com/@shieldspectrum
