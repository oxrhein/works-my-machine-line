# Works on My Machine: The Funniest One-Line AI Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/oxrhein/works-my-machine-line/rank.svg)](https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/oxrhein/works-my-machine-line/reward.svg)](https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

An entry for the make.fun bounty
"Works on My Machine: The Funniest One-Line AI Excuse":
https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8
([bounty page](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8))

## The line

> My machine has the one Python version, the one missing folder,
> and the emotional-support .env file your laptop refuses to meet.

The README only ever said "works on my machine". This is the
straight-faced confession behind it: one exact Python version,
one folder that exists nowhere else, and an .env file with
feelings that your laptop will not be introduced to.

## How it runs

```sh
python3 main.py
```

The program checks the line against the 280-character gate and
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or to
`/output/entry.txt` when that variable is not set. The output
folder is created if missing, but never deleted or emptied.
Only the Python standard library is used.
