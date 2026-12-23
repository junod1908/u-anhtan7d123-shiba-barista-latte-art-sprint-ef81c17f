# Rosetta and Roast

[![make.fun · u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![rank](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/junod1908/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/rank.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![reward](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/junod1908/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/reward.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)

Entry for the make.fun bounty
[Shiba Barista Latte Art Sprint](https://make.fun/c/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f).

One original picture of a focused Shiba Inu barista pouring latte
art into a ceramic cup. A single large hero: red-and-tan Shiba in a
mustard apron, tongue tip out in concentration, one paw on the steel
pitcher, a visible white milk stream landing in a big cream cup
where a crisp rosetta is already forming. Warm cafe behind, espresso
machine soft at the edge, nothing else competing — the joke is how
seriously this dog is taking the pour.

## Run

```bash
python3 main.py
ls -l /output/entry.png
```

`main.py` copies `assets/entry.png` (1024x1024, under the kit's
1 MiB gate) to `/output/entry.png` (or `./output/entry.png` when
`/output` is not writable, for local runs). No dependencies,
no network.

## How it was made

Built with the Kantor 3-agent pattern: a Sybil DeepSeek builder
ranked twelve image concepts against the kit's judge brief (warm,
sharp-eyed picture judge, pairwise, z-ai/glm-5.3-flash); the
tongue-out precision pour won. The artwork was generated from that
concept, checked at full size and at 300px (Shiba, apron, stream,
and rosetta all read at a glance), and a Sybil Qwen checker passed
it with no fatal defect.
