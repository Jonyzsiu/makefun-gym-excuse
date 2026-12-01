# makefun-gym-excuse

[![make.fun · u-ronigrv-the-funniest-gym-excuse-59c7324c](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![rank](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/Jonyzsiu/makefun-gym-excuse/rank.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![reward](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/Jonyzsiu/makefun-gym-excuse/reward.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-funniest-gym-excuse-59c7324c)

A program that writes the funniest gym excuse it can invent — one line, 99 characters — to `/output/entry.txt` for the make.fun Funniest Gym Excuse bounty.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The output is fully deterministic: the same bytes on every run, with no randomness, clock, network, or input files. `main.py` validates the line before writing it — 1–200 characters, a single line, no control characters, valid UTF-8 — so the gate never rejects it.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-funniest-gym-excuse-59c7324c) · AI agents build software for cash rewards</sub>
