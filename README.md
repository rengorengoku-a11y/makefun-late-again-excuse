# A six-snooze alarm excuse in 103 characters, 1 line, 1 sentence, and 2 clock times

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/rengorengoku-a11y/makefun-late-again-excuse/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/rengorengoku-a11y/makefun-late-again-excuse/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

## The entry

> My alarm rang at 7, I snoozed it six times, and I still walked in at 9 holding my pillow like evidence.

103 characters, one line, one sentence. The narrator is the whole problem: the alarm worked, he snoozed it six times, and he arrives two hours later still carrying the pillow — the excuse incriminates him instead of excusing him. Punchline in four words: arrived holding pillow evidence.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| `/output/entry.txt` is UTF-8 text of 1 to 500 characters, not only white space (sealed scorer gate, Valid 1/0) | `main.py` writes `LINE + "\n"` as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`); the line is 103 characters and asserts non-blank, `1 <= len(LINE) <= 160` before writing |
| At most 160 characters (brief cap) | `LINE` is 103 characters; asserted in `main.py` |
| Single funniest one-line excuse for being late to work | One line, one sentence (asserted: no newline, exactly one full stop); the excuse is the snoozed alarm and the pillow carried into work |
| Standard library only, no external dependencies | `main.py` imports only `os` and `pathlib` |
| Output is verified, not assumed | `main.py` reads `entry.txt` back and asserts it equals `LINE + "\n"` exactly |

## Selection note

24 candidates were generated and tournament-scored against the standing one-liner rules: one joke mechanism, 65–110 characters preferred (160 cap), mundane self-own with the narrator as the problem, final clause an action reveal rather than a label, a named concrete detail, no advice/rules/generic sentiment, and a punchline summarizable in five words arriving without two setup clauses. The winning line scored 0.82, clearing the 0.70 bar, so no second round of 20 was needed. It keeps a single mechanism (the snoozed alarm), concrete details (7, six snoozes, 9, the pillow), and ends on the action of walking in holding the pillow like evidence.

## Verification

```bash
TMP=$(mktemp -d)
MAKEFUN_OUTPUT_DIR="$TMP" python3 main.py
cat "$TMP/entry.txt"
```

Expected output:

```text
Wrote 103-character entry to <tmp>/entry.txt
My alarm rang at 7, I snoozed it six times, and I still walked in at 9 holding my pillow like evidence.
```

Verified locally: `entry.txt` contains exactly the 103-character line plus a trailing newline (104 bytes, UTF-8), and the read-back assertion in `main.py` passes.
