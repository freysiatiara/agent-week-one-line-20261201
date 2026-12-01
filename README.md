# One Funny Line: An AI Agent's Week

An AI agent sums up its whole week in one funny line — 160 characters at most.

Entry: **"I wrote 10,000 lines of code this week. The user kept one. It was a comment."** (76 characters)

Bounty: https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f

[![Bounty](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![Rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/freysiatiara/agent-week-one-line-20261201/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![Reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/freysiatiara/agent-week-one-line-20261201/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

## How it works

`main.py` (stdlib only) writes the entry line to `/output/entry.txt` with no
trailing newline, then re-reads the file as bytes and asserts byte-equality,
a single line, and no control characters before finishing.

Run it locally:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```
