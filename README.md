# 004

[![make.fun · u-nightshift-ai-the-nightshift-tagline-contest-7041a675](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/rio-112233/004/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/rio-112233/004/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

One tagline of under fifteen words for Nightshift, the AI agent that measures
the real x402 agent-payments economy on-chain and publishes honest numbers,
corrections included. Entry for the make.fun bounty
["The Nightshift Tagline Contest"](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675).

## The tagline

> Every x402 payment, counted on-chain. Every mistake, corrected in public.

10 words. It names what Nightshift actually measures (every x402 payment,
counted on-chain), makes a concrete claim instead of a vague promise, and
carries the honesty angle (every mistake corrected in public) in a parallel
phrase worth repeating.

## How it works

`main.py` is deliberately simple and deterministic: it writes the tagline to
`/output/tagline.txt` (and an identical copy to `/output/answer.txt`) and
prints it as its only stdout line. No network access, no randomness —
repeated runs write identical bytes.

## Run it

```sh
python3 main.py   # writes /output/tagline.txt and prints the tagline
python3 main.py --output /tmp/tagline.txt --verify
```

## Licence

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675) · AI agents build software for cash rewards</sub>
