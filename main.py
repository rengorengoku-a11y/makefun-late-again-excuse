#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun bounty.

Competition: u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61
Gate: /output/entry.txt must be UTF-8 text of 1 to 500 characters,
not only white space. Brief cap: at most 160 characters, a single
funniest one-line excuse for being late to work.

Selection: 24 candidates were generated and tournament-scored against
the standing one-liner rules (one joke mechanism, mundane self-own,
final clause an action reveal, named concrete detail, punchline
summarizable in five words). The winner scored 0.82, clearing the
0.70 bar. Its punchline in four words: arrived holding pillow evidence.
"""

import os
from pathlib import Path

LINE = (
    "My alarm rang at 7, I snoozed it six times, and I still "
    "walked in at 9 holding my pillow like evidence."
)


def main() -> None:
    assert LINE.strip(), "entry must not be only white space"
    # Gate allows 1-500 characters; the brief tightens that to 160.
    assert 1 <= len(LINE) <= 160, f"entry length out of range: {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "entry must be one sentence"
    )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", "read-back verification failed"
    print(f"Wrote {len(LINE)}-character entry to {entry_path}")


if __name__ == "__main__":
    main()
