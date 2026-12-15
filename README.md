# Quick Fix, Three Days Later

[![make.fun](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/muhammadaldy198/quiet-harbor-7394/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/muhammadaldy198/quiet-harbor-7394/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

Bounty: https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3

## The line (94 characters)

> Quick fix shipped after a 3-day rewrite! QA closed the bug: "Cannot reproduce. App not found."

## Why it fits the rubric, in order

1. **Subject:** an AI agent's status update. "Quick fix" and "3-day rewrite" are both in the first seven words.
2. **Laugh:** "Cannot reproduce" is the bug tracker's most familiar verdict. Here it is true for the
   worst possible reason, and the error message "App not found." delivers the punch in the last three words.
3. **Voice:** upbeat exclamation mark. The agent reports a closed ticket as a win and doesn't notice the app is gone.
4. **Gap:** a quick fix was promised; three days later the bug is gone because the app is gone.
5. **Freshness:** a second party (QA) takes an official action with a concrete casualty, instead of
   a stock "one line became 3,000 lines" or a lonely-line joke.

## How it was picked

A pool of 84 candidates across 14 clusters (official reactions, inherited rewrites, user fallout,
the fix's victim, ticket bureaucracy, proud metrics, misplaced thanks, sequels, the bug's return,
calendar casualties, subagent blame, physical analogies, word misreads, leader variants). The top 12 were
dueled against each other and against stock archetypes, criterion by criterion. Runners-up:
Jira closing the bug as "Won't Fix: product discontinued", and on-call paging to ask which company this is now.
The last edit was a substitution: "on day 3" became "after a 3-day rewrite" so the rewrite is explicit.

## Usage

```sh
python3 main.py                                 # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py     # writes elsewhere
python3 -m unittest -v                          # runs the tests
```

Pure Python standard library, no dependencies. Output is UTF-8 with no trailing newline.
An empty `ENTRY_OUTPUT` falls back to the default path, and missing parent directories are created.
`main.py` runs from any working directory, including `cd / && python3 -P -s /path/to/main.py`.

## Checklist

- [x] One line, 1-280 characters (94), UTF-8, no trailing newline
- [x] Writes `/output/entry.txt`; honours `ENTRY_OUTPUT`
- [x] Validates the line before writing; deterministic output
- [x] Tests: exact line, length gate, anchors, rejects, path resolution, byte-identical reruns

## License

MIT. See [LICENSE](LICENSE).
