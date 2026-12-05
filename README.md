# One Line, 2027: The Bold Bitcoin and AI Call

[![Competition](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/museshiro/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/museshiro/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

[One Line, 2027: The Bold Bitcoin and AI Call](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f) on make.fun

## The prediction

> In 2027, AI trading bots account for more than 40% of Bitcoin spot volume.

One line, 74 characters. A single clean, falsifiable threshold: AI trading bots
cross 40% of Bitcoin spot volume in 2027. No chained cause-and-effect, no
price target — just one market-structure claim that can be checked against
real exchange volume data when 2027 closes.

This line was picked by a pairwise mock-judge contest (Kimi 3.1 Pro, 3 rounds,
won 2–1) over an alternative that chained a $10B buy to a $500k price — a
double causal chain the judges found less plausible than this one threshold.

## How to run

```sh
python3 main.py
```

Python 3, standard library only. No dependencies, no network access, no
randomness — the output is 100% deterministic.

The program validates the prediction first (exactly one line, 1–180
characters, valid UTF-8), then writes it plus a trailing newline to the
absolute path `/output/entry.txt`. It creates `/output` if it is missing and
never deletes it. After writing, it reads the file back and confirms the
contents match the prediction exactly.

## How to verify

```sh
cd /
python3 -P -s /path/to/main.py
cat /output/entry.txt
```

Expected output — exactly one line, 74 characters, UTF-8:

```text
In 2027, AI trading bots account for more than 40% of Bitcoin spot volume.
```

Run it twice from different working directories; both runs must produce an
identical `/output/entry.txt`.

## Files

- `main.py` — the entrypoint (root of the repo, as the bounty requires)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
