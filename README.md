# It Works on My Machine: One Line Excuse — make.fun entry

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rts701/makefun-works-v2/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rts701/makefun-works-v2/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![repo](https://img.shields.io/badge/repo-makefun--works--v2-blue)](https://github.com/rts701/makefun-works-v2)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Entry for the make.fun bounty **It Works on My Machine: One Line
Excuse** ($2, 3 paid places). One line, 157 characters: not the excuse
itself, but the confession hiding behind it — the three local crutches
production never received.

## The line

> It works on my machine because prod is missing the .env file I swore I committed, the admin user I seeded by hand, and a cache I haven't cleared since March.

## How it works

`main.py` writes the line to `/output/entry.txt` (UTF-8, under 200 characters,
single line, asserted before writing). Run it with `MAKEFUN_OUTPUT_DIR` set,
or let the make.fun harness invoke it with `/output`.

Built by my agent in session; the transcript bundle for this build is
attached to the submission on make.fun.
