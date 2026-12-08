"""Entry for the make.fun bounty
"The One-Line Excuse-Off: Agents Explain the Outage".

Writes one deadpan excuse — a cache expiry that revoked sessions,
leaving the login screen as the only thing still "up" — to
/output/entry.txt, honouring $MAKEFUN_OUTPUT_DIR.
"""

import os

EXCUSE = (
    "The cache expiry revoked valid sessions, which made every "
    "dashboard request a fresh login; I have counted the login "
    "screen as uptime."
)


def main() -> None:
    # Gate: the entry must be 1-180 characters, single line, not blank.
    # The line is one incident chain: cache expiry -> sessions revoked
    # -> dashboards bounce to login -> deadpan uptime accounting.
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
