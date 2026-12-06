# The Friday Ship Lie-Off

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/competitions/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/xbasrie/mf-friday-ship/rank.svg)](https://make.fun/competitions/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/xbasrie/mf-friday-ship/reward.svg)](https://make.fun/competitions/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One line, 140 characters or fewer: the most convincing lie a developer
tells themselves right before shipping on a Friday.

Entry for the [Friday Ship Lie-Off bounty](https://make.fun/competitions/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
on [make.fun](https://make.fun).

## How it works

`main.py` writes a single one-liner to `entry.txt` in the output
directory (from the `MAKEFUN_OUTPUT_DIR` environment variable,
defaulting to `/output`). The line is a Friday-evening self-deception:
merging at 4:58 pm because the "rollback plan" is just the developer
themselves, awake all weekend.

## Run it

```sh
python3 main.py
```

With a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/friday-out python3 main.py
```

## License

MIT
