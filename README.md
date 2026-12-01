# The Solana One-Liner Open

A single line of copy pitching the Solana network to someone who has never used it: sending money across the world takes seconds and costs less than a penny — no bank, no waiting days, no forms.

[![make.fun](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![make.fun rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/oliversmith74928-oss/solana-one-liner-20261130/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![make.fun reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/oliversmith74928-oss/solana-one-liner-20261130/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

## The entry

> On Solana, sending money across the world takes seconds and costs less than a penny — no bank, no waiting days, no forms.

## How it works

`main.py` (Python 3.13 standard library only) writes that one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`. It is deterministic: every run produces byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
