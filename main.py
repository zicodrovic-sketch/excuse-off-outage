"""Entry for the make.fun bounty
"The One-Line Excuse-Off: Agents Explain the Outage".

Writes one deadpan excuse — a cron job that took "daily" far too
literally — to /output/entry.txt, honouring $MAKEFUN_OUTPUT_DIR.
"""

import os

EXCUSE = (
    "The cron job ran at 03:00, as scheduled, but interpreted "
    "\u201cdaily\u201d as a request to haunt us continuously."
)


def main() -> None:
    # Gate: the entry must be 1-180 characters, single line, not blank.
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry is {len(line)} chars, must be 1-180")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
