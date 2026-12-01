# Standup Alibi Sprint

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/yudhisutawan77/makefun-standup-alibi/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/yudhisutawan77/makefun-standup-alibi/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
competition on [make.fun](https://make.fun): the funniest one-line excuse for
missing the morning standup.

## Entry

> My smart speaker heard me say 'snooze the standup' and helpfully cancelled the meeting for the whole team.

(106 characters, one sentence.)

## How it works

`main.py` (Python 3, standard library only) writes the entry text to
`/output/entry.txt`. The output location resolves in this order:

1. `ENTRY_OUT` — a file path, or a directory (then `entry.txt` inside it)
2. `MAKEFUN_OUTPUT_DIR` — `entry.txt` inside it
3. `/output/entry.txt`
4. `entry.txt` in the current working directory (last resort, if the
   earlier locations are not writable)

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
