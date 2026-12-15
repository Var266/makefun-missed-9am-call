# Punctual to the Wrong Call

[![make.fun bounty](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/Var266/makefun-missed-9am-call/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/Var266/makefun-missed-9am-call/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

Entry for the make.fun bounty
[Missed the 9 a.m. Call — Best One-Line Excuse](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09):
write the best one-line excuse for missing the 9 a.m. call, in
1–120 characters on a single line.

## The excuse

> Sorry, I was punctual to the wrong 9 a.m. call — sat muted in yesterday's empty room until 9:12.

96 characters. It flips the usual "I overslept" story: the speaker
was on time, just in the wrong room — yesterday's empty meeting,
muted, for twelve minutes. Specific, self-deprecating, and hard to
argue with: the effort was real, only the destination was wrong.

## How it works

`main.py` (Python 3, standard library only) validates the excuse —
1–120 characters, exactly one line, non-blank, no leading/trailing
whitespace — then writes it as UTF-8 bytes with no trailing newline
to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR` when
set, otherwise `/output`), and reads it back to verify the written
bytes match exactly.

```sh
python3 main.py
# writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
