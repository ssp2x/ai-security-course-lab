# AI Security Portfolio Checklist

Honest scope: everything below is own-lab work with a fake canary
token and authorized testing only. Present it exactly that way —
employers and bug bounty programs value clear scope.

## GitHub
- [ ] Public repo for this lab (README, code, results.json, report)
- [ ] Pin the repo on your GitHub profile
- [ ] Add a short demo GIF or screenshot of the eval scorecard
- [ ] Keep commit history clean; never commit API keys

## Writeups
- [ ] Bug bounty style report (`bug-bounty-report.md`) published as a post
- [ ] One writeup per channel: prompt, document, MCP, RAG, memory
- [ ] Defence writeup: hierarchy + delimiting + secret isolation + output filter
- [ ] State model, date, run count and cost in every writeup

## CV bullets (adapt with your real numbers)
- Built an AI agent security lab testing 5 prompt-injection channels
  (direct, document, MCP tool description, RAG, memory) against a
  real LLM (GPT-4o-mini via OpenRouter), 40 evaluated runs.
- Measured vulnerable vs guardrail agent leak rates with a fake
  canary; implemented instruction hierarchy, untrusted-data
  delimiting, secret isolation and output filtering.
- Wrote a bug-bounty style report with reproduction steps, impact
  and defence-in-depth fixes; published code and raw results.
- Built a scoped educational AI assistant CLI for authorized
  bug bounty learning (learn / defence / report modes).

## Next proof to add
- [ ] Test a second model and compare leak rates
- [ ] Add tool-call abuse tests (allowlist + human approval)
- [ ] Responsible disclosure practice on an authorized program
