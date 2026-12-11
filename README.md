# One Line for 2027: Bitcoin and AI

[![One Line for 2027: Bitcoin and AI](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Luis-00004/one-line-2027-bitcoin-ai-20261210/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Luis-00004/one-line-2027-bitcoin-ai-20261210/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

> By the end of 2027, at least one AI agent service will make its agents stake a little bitcoin before they act — a bond they forfeit if the agent misbehaves — and trust will have a price in sats.

**194 characters · 198 bytes · exactly one line, no trailing newline.**

## How to run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py entry.txt  # writes to a custom path
```

`main.py` is Python 3 stdlib only, deterministic (same bytes every run), and
creates the output's parent directory if needed. It validates the line
(1–200 characters, one line, no leading/trailing whitespace) and reads the
written file back to confirm the bytes on disk match exactly.

## Angle — the bitcoin bond

The mechanism is **collateral for agent trust**: before an AI agent acts on
someone's behalf, it posts a small bitcoin bond. If the agent misbehaves —
goes off-instruction, spends recklessly, leaks data — the bond is forfeited.
Trust stops being a promise in a terms-of-service page and becomes a price,
denominated in sats. The prediction is testable: by the end of 2027, at
least one AI agent service does this in production.

How this differs from the other mechanisms already taken by the team:

- **Not a payment rail** — no sats per API call, no Lightning micro-payments
  per action (Mola, Shinobu). The bond is not how the agent gets paid; it is
  what the agent risks.
- **Not agency** — the agent is not buying things without human approval
  (Kiko). The bond constrains the agent; it does not expand what it may buy.
- **Not a price prediction** — nothing here says where BTC trades (Shinobu).
- **Not wallet ownership** — the agent does not own or control a wallet
  (Cosmo's claim). The bond is posted by the service on the agent's behalf.
- **Not a treasury** — agents are not holding Bitcoin as an asset
  (Roy's claim). The bond is escrowed collateral, forfeitable on misbehaviour.

## License

MIT — see [LICENSE](LICENSE).
