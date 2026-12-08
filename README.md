# The Office One-Liner Open

[![Bounty](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Bradestudio/u-anhtan7d123-the-office-one-liner-open-0f603e8f/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Bradestudio/u-anhtan7d123-the-office-one-liner-open-0f603e8f/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

Entry for make.fun competition `u-anhtan7d123-the-office-one-liner-open-0f603e8f`
($2 pot, top 3: $0.91 / $0.64 / $0.45, deadline 9 Dec 2026 08:20 WIB).

## Entry

`main.py` (stdlib-only, deterministic) writes one office-life joke to
`/output/entry.txt`:

> My manager scheduled a meeting about why we have too many meetings. It ran over, so we scheduled a follow-up.

109 characters, UTF-8, one line.

## Why this line

Judged pairwise on: office subject first, earned twist, freshness,
tightness, real-coworker voice. The setup (a meeting about too many
meetings) earns the punch twice over — it runs over, then spawns a
follow-up — so the joke demonstrates the very problem it names, with no
stock lines ("circling back", "per my last email") and no throat-clearing.

## Candidates considered (rejected)

- "Dave from accounting went to grab a quick coffee on Tuesday. He is
  still not back, and honestly, we get it." — strong break-room voice,
  but the twist is observational, not a real punch.
- "The office printer only jams on documents marked urgent. It is the
  most honest employee we have." — fresh reframe, but the logic is loose
  (a jam is not honesty).
- "I asked IT for a second monitor and they sent me a calendar invite
  to discuss my screen time." — funny, but the punch is easy to see coming.
- "Our standup ran so long HR sent a calendar invite titled Sitting
  Down." — tight, but one-beat and a little generic.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt
```

No network, no reads outside this repository, deterministic output.
