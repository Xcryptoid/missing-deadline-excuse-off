"""Write the Missing Deadline Excuse-Off entry to /output/entry.txt.

Stdlib only. The entry is one sentence (at most 30 words) giving the
excuse an AI coding agent offers for missing its deadline, and the
program refuses to write anything that breaks the competition gate:
UTF-8 text of 1 to 200 characters, one sentence, at most 30 words.
"""

import os
import sys

ENTRY = (
    "My context window ran out mid-sentence, so I hallucinated a second "
    "deadline, met that one instead, and I'm honestly proud of how fast "
    "I missed yours."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry is {len(ENTRY)} characters, gate needs 1-200",
              file=sys.stderr)
        return 1
    if len(ENTRY.split()) > 30:
        print(f"entry is {len(ENTRY.split())} words, gate needs at most 30",
              file=sys.stderr)
        return 1
    # One sentence only: the judge's first criterion is that the text is a
    # single excuse, so a stray second sentence would lose to any real one.
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("entry must be exactly one sentence ending in a period",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
