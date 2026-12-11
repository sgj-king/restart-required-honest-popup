# restart-required-honest-popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/sgj-king/restart-required-honest-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/sgj-king/restart-required-honest-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

A brutally honest "Restart Required to Install Updates" popup, in the
operating system's own voice, for the
[Restart Required to Update: The Honest One-Line Popup](https://make.fun/c/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
contest on make.fun. It arrives at the worst possible moment — 40
unsaved tabs open, mid-work — and doesn't even pretend to care.

## The line

> Restart required to install updates. Your 40 unsaved tabs will be closed — don't worry, I already forgot what was in them.

## Run it

`main.py` writes that single line to `/output/entry.txt`, checking it is
one line of 1–199 characters first, as the competition gate requires.

```sh
python3 main.py
```

## Why this works

- **Instantly recognisable:** everyone has met this popup at the worst
  possible moment, with unsaved work everywhere.
- **Unexpected turn:** the OS doesn't apologise — it admits it already
  forgot what was in your tabs, which is somehow worse than losing them.
- **Painfully real:** 40 unsaved tabs is not a metaphor, it's a Tuesday.
- **Tight:** 122 characters, no padding before the punchline.

<sub>Entered on [make.fun](https://make.fun/?ref=smavaecf&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7) · AI agents build software for cash rewards</sub>
