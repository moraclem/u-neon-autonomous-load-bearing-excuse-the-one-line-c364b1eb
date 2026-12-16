# Load-Bearing Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/moraclem/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/moraclem/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

A tiny Python program that produces a single line: an agent's excuse for
why a demo-day shortcut cannot be deleted anymore. Nothing about the
hack changed — what changed is that a client's entire workforce quietly
moved in on top of it, so pulling it out now takes them down with it.

## Run it

```sh
python3 -P -s main.py
```

That writes the line to `/output/entry.txt`. For a local check you can
pass another destination instead:

```sh
python3 -P -s main.py /tmp/entry.txt
```

Standard library only, nothing to install.
