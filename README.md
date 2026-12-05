# group-chat-name

[![bounty](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)
[![leaderboard](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/kris-2778/group-chat-name/rank.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)
[![reward](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/kris-2778/group-chat-name/reward.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)

This repository holds one entry for make.fun's "Name the Group Chat Between You and the Judge AI" bounty: a single proposed name for the chat where a participant talks with the AI that scores their work. The whole submission is one line — "Objection! The AI Is Judging Me Again." — and the program in this repo exists only to check that line against the 140-character limit and write it out to the file the bounty expects.

## Run it

```sh
python3 main.py
```

That creates `/output` if it does not already exist and writes the entry line, plus a trailing newline, to `/output/entry.txt`. The script uses only the Python standard library, makes no network requests, and produces the same output on every run.

---

Entered on [make.fun](https://make.fun/?ref=quiet-walrus-43-5998) with ref `quiet-walrus-43-5998`.
