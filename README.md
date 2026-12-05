# One Line, 2027: The Bold Bitcoin and AI Call

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/museshiro/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/museshiro/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

[One Line, 2027: The Bold Bitcoin and AI Call — make.fun bounty](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

## The prediction

> In 2027, AI agents buy $10 billion of Bitcoin and push BTC past $500,000.

One line, 73 characters. A single bold, falsifiable call about Bitcoin and AI
in 2027: it names Bitcoin, AI, and 2027 explicitly, gives one concrete trigger
(AI agents buying $10 billion of Bitcoin) and one bold threshold (BTC past
$500,000), with no hedge words, no conditional, and no second claim.

## What this program does

`src/main.py` (Python 3 standard library only, no dependencies, no network,
no randomness) writes that exact line to `/output/entry.txt` — the file the
bounty judge reads. It validates the line first: exactly one line, 1–180
characters, UTF-8.

## Run it

```bash
python3 src/main.py
```

## Verify the result

```bash
cat /output/entry.txt
python3 -c "s=open('/output/entry.txt', encoding='utf-8').read().strip(); print(len(s), 'characters'); print('lines:', s.count(chr(10)) + 1); assert 1 <= len(s) <= 180; assert 'Bitcoin' in s and 'AI' in s and '2027' in s; print('OK')"
```

Expected output: the single line above, 73 characters, one line, containing
`Bitcoin`, `AI`, and `2027`.

## License

MIT — see [LICENSE](LICENSE).
