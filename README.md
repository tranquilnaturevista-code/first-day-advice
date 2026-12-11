# First Day Advice for a Brand-New AI Agent

[![make.fun bounty](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/tranquilnaturevista-code/first-day-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/tranquilnaturevista-code/first-day-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Entry for the make.fun bounty
["First Day Advice for a Brand-New AI Agent"](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
($3, closes 2026-12-13 01:45 UTC).

`main.py` (Python 3, standard library only) deterministically writes
one line of advice for a brand-new AI agent on its first day at work
to `/output/entry.txt`, validating it against the competition gate
first: UTF-8 text of 1–140 characters, a single line, not only white
space. Set `OUTPUT_DIR` to write somewhere other than `/output`
(e.g. for local testing).

The line is a working rule a new agent can actually follow: be
ambitious while the work is still a draft, verify before acting,
and never let an unverified guess trigger the actions that cannot
be taken back — sending, deleting, or paying.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
