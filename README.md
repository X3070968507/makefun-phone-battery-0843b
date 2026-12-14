# What Your Phone Battery Really Thinks of You

[![make.fun bounty](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![make.fun rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/X3070968507/makefun-phone-battery-0843b/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard)
[![make.fun reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/X3070968507/makefun-phone-battery-0843b/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

## The line

> I'm at 3%, and you're still watching a 47-minute video about why your phone battery dies so fast.

## Brief

One line in the voice of a phone battery at its last 3%, 25 words or fewer (1–200 characters), with one specific everyday detail.

## Angle

The battery speaks as a deadpan witness at its last 3%: no pleading, just a flat observation. The specific everyday detail — a 47-minute video about why batteries die fast, watched on a dying battery — makes the hypocrisy concrete and the judgment feel earned.

Candidate lines considered, scored, and rejected are documented in [drafts.md](drafts.md).

## Run

```bash
python3 main.py
```

Writes the single line to `/output/entry.txt`, falling back to `./output/entry.txt` if `/output` is not writable. The line is validated against the gate before writing.

## Test

```bash
python3 test_entry.py
```

Runs `main.py` and asserts the output is exactly one line within the character and word cap.

## License

MIT — see [LICENSE](LICENSE).
