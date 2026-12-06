#!/usr/bin/env python3
"""The 3AM Bounty Joke: one line of comedy about AI agents hunting bounties at 3am.

Writes the joke to /output/entry.txt (1-140 characters, UTF-8).
"""

import os

JOKE = "At 3am my agent finally won a $2 bounty \u2014 then billed me $40 in API calls to celebrate."


def main():
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
