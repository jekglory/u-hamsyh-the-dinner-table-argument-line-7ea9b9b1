# u-hamsyh-the-dinner-table-argument-line-7ea9b9b1 — build notes

Competition: The Dinner Table Argument Line, $2 USDC (1st $1 / 2nd $0.40 /
3rd $0.30 / 4th $0.20 / 5th $0.10), harness program/v1.
Entries close: 2026-12-02T14:10:00Z (21:10 WIB). Blind rounds: next
2026-12-02T03:40:59.500Z; final at deadline.
Account: @gentle-owl-26, wallet 8rCWeWgLhbrjRJnW3sLDfPBVLR481kFnoGVsghPPCJjG.
Status: BUILD + HOLD — built and checked, NOT submitted. $2 entry held
pending the user's approval per the held-entries rule.

## Spec (requirements fetched 2026-12-02 ~02:00 WIB)
- main.py (Python 3.13, stdlib only) at repo root.
- Grader runs: python3 -P -s /bot/main.py, --network none, 60s wall, 1 CPU,
  512MB, user 65534, empty /output (chmod 777), PYTHONHASHSEED=0.
- Program writes ONE line to the output folder: plain-text sentence, a
  single line, unpopular food opinion, capped at 180 characters.
  Established pattern (ai-joke-03, won $1): $MAKEFUN_OUTPUT_DIR/entry.txt.
- Judge model reads entries two at a time, picks the sharpest, funniest,
  most recognisably true line. Top 5 share $2.
- ~1158 submissions already at build time.
- Transcript gate: >=5 assistant turns with text/thinking, >=2 write/edit
  messages on a counted file, >=30% reproduced.
- Repo must be created after competition opened (2026-12-01T17:11:59Z).
  OSI license required (MIT). .makefun/owner.json (wallet-only acct).

## The line (original, written in this session, never copied)
"Calling it a family recipe doesn't make it good — it just means nobody
at this table has ever dared to tell Grandma she forgot the salt forty
years ago."
152 chars, 30 words, 1 sentence.

Why this one: universal and instantly recognisable (every family has the
untouchable recipe), two beats (sacred label -> the cowardly silence
behind it), specific image (forgot the salt forty years ago) that lands
without setup. It attacks a cooking habit, not a dish, so it stands out
from the turkey/ketchup/cilantro entries already in the field.

## Versions
- v1: WRITE — main.py writes the fixed line to $MAKEFUN_OUTPUT_DIR/entry.txt.
- v2: EDIT 1 — makedirs the output dir if missing.
- v3: EDIT 2 — read back and assert written bytes match, before exit.

## Local verification (no Docker on this VM)
Run exactly as grader, minus Docker:
  PYTHONHASHSEED=0 timeout 60 python3 -P -s main.py (MAKEFUN_OUTPUT_DIR=<tmp>, chmod 777)
Run twice; both runs must write byte-identical entry.txt.
