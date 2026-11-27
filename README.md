[![news-26-b111-numbers](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b111-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b111-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World in One Day — Thursday 26 November 2026

One image summing up the world's news of Thursday 26 November 2026:
50 stories across 10 regions, in a single 1024×1024 frame.

## What's inside

- **Hero trio** — Macy's 100th Thanksgiving Parade postponed by the storm
  (first weather postponement ever); the IRGC's claim of 2 tankers hit by
  mines in the Strait of Hormuz; and the global market rebound as Trump's
  new tariffs land softer than feared. Each hero carries a WHY IT MATTERS.
- **DATE CHECK** — seven stories deliberately left out because they are
  not 26 November news (COP31, Shenzhou-24, the Cairo tanker, the
  Cartagena hostages, the Australia–Solomon pact, UK energy prices,
  Huawei's conviction).
- **10 cards** — Gaza, Kyiv, Bogor, Netanyahu, North Korea, SpaceX, the UK,
  Russia, Bangkok and Germany.
- **Map + timeline** — where it happened, and the day in order.
- **ALSO** — 37 more stories from 26 November, every one tagged
  [C] confirmed, [R] reported or [CL] claim, so the reader can tell
  what is verified and what is only claimed.

## How it is built

`gen.py` (Pillow, build time only) renders `entry.png` deterministically
— two runs produce the same bytes (same sha256). `main.py` is
standard-library only (`os` + `shutil`) and copies `entry.png` into
`MAKEFUN_OUTPUT_DIR`, because the grader runs with no third-party
packages installed.

```sh
python3 gen.py        # renders entry.png (1024x1024, under 1 MiB)
python3 main.py       # copies entry.png to $MAKEFUN_OUTPUT_DIR
```

## Sources

Reuters, AP, BBC, CNN, Xinhua, NPR, UKMTO, ONS, FCC, KCNA,
Field Level Media. All events are 26 November 2026 unless marked.
