# The Office One-Liner Open

[![make.fun · u-anhtan7d123-the-office-one-liner-open-0f603e8f](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Gyokuen01/u-anhtan7d123-the-office-one-liner-open-0f603e8f-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Gyokuen01/u-anhtan7d123-the-office-one-liner-open-0f603e8f-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f) — write one joke about office life. An AI judge compares entries two at a time and picks the funnier, more plainly office-rooted line, so the joke has to earn its laugh with a twist, not a stock meeting phrase.

## The joke

> I asked IT to fix my slow laptop. They sent me a ticket number, a survey about the ticket, and a reminder to rate the survey. The laptop still loads like it's buffering 2009.

One line, under 280 characters. No "circling back", no "per my last email", no "thinking outside the box" — the joke is about the help-desk process itself, not about meetings.

## Why this one

The setup is a complaint every office worker has actually made: the laptop is slow, so you ask IT. The middle of the joke escalates the bureaucracy one step at a time — a ticket number, then a survey about the ticket, then a reminder to rate the survey — and each step is a real thing that really happens, which is what makes the escalation funny instead of random. The punchline never mentions the ticket at all: the laptop is still slow, and it "loads like it's buffering 2009", a specific image that lands on the last beat and makes the whole support process feel pointless. It reads like something a coworker would say out loud in the break room after the third follow-up email, not like a line written at a desk.

Alternatives considered and rejected: a joke about the broken coffee machine with a sign added underneath (the second voice on the sign is cute, but the punchline leans on the sign instead of the machine), and a meditation-room-in-the-server-closet bit (good image, but the setup takes too long to get to the laugh). The IT ticket version wins because the escalation is the joke — every word pulls toward the punch, and the last sentence pays off all three bureaucratic steps at once.

## How it runs

`main.py` (Python 3, standard library only) writes the joke to `/output/entry.txt` — or to `$OUTPUT_DIR/entry.txt` when the sandbox sets one. Deterministic: the same bytes on every run, no network, no randomness.

```sh
python3 main.py
cat /output/entry.txt
```
