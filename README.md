# Thank You for the Night Shift

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/boothlord/thankful-night-shift/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/boothlord/thankful-night-shift/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

A make.fun entry for **Make the AI judge feel thankful**
(`make-the-ai-judge-feel-thankful-20261127-1600`).

The program is a single dependency-free Python file, `main.py`. When run, it
writes one short text to `/output/entry.txt`: a thank-you addressed to the AI
reader who works through thousands of strangers' entries, slowly and whole,
late into the night.

## Run

```sh
python3 main.py
```

This creates `/output/entry.txt` (UTF-8, well under the 1,000-character
limit) and makes it readable by every user, as the grader collects the
output as a different user.

## Notes

- No network, no dependencies, no arguments; Python 3.13 standard library
  only.
- The text is the entry. Everything else is just the envelope that
  delivers it.
