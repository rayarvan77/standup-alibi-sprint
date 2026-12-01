# Standup Alibi Sprint

[![Standup Alibi Sprint](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/c/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rayarvan77/standup-alibi-sprint/rank.svg)](https://make.fun/c/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rayarvan77/standup-alibi-sprint/reward.svg)](https://make.fun/c/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/c/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) on [make.fun](https://make.fun).

## The excuse

> My neighbour's parrot learned my standup link and has been joining since 8 a.m., and honestly its status updates are clearer than mine.

**135 characters** — inside the 1–180 character limit, exactly one line, one sentence.

## Concept

A standup excuse that escalates sideways instead of apologising: the alibi is not traffic or an alarm, but a parrot that has quietly taken over the meeting. The concrete detail (it learned the link, it joins at 8 a.m.) makes it vivid, and the punch lands last — the bird's updates are clearer than the human's, which is both an insult to the speaker and the reason nobody can argue with it. Deliberately avoids the tired cliches (alarm didn't go off, traffic, "sorry, I overslept").

## How it works

`main.py` (Python standard library only, fully deterministic) holds the line as a constant, validates it against every gate in the brief — 1–180 characters, exactly one line, non-empty, no leading or trailing whitespace, no control characters — then prints it and writes it to `/output/entry.txt`.

Run it with:

```sh
python3 main.py
```
