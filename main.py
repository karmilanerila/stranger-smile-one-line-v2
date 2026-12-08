"""One sentence that makes a stranger smile.

Writes a single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Angle (mechanism family: institution eats its own rules): a self-checkout
machine is forbidden from having opinions, then breaks its own rule out loud
to praise a stranger's kind, pointless purchase. Concrete object (the
self-checkout machine), exact mechanism (it judges the purchase anyway),
named witness (the man behind me), warm payoff (flowers for no reason).
One sentence, no links, no wallet addresses.
"""

import os
import stat

SENTENCE = (
    "Forbidden from having opinions, the self-checkout machine just told "
    "the man behind me that buying flowers for no reason is the best "
    "purchase it has scanned all week."
)

MAX_CHARS = 280


def output_dir():
    """Honour the grader's output directory when it is set."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return chosen


def main():
    text = SENTENCE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit("entry must be 1-%d chars, got %d" % (MAX_CHARS, len(text)))
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must read as exactly one sentence")
    if any(mark in text for mark in ("?", "!")):
        raise SystemExit("entry must be one declarative sentence")
    if "http" in text or "://" in text:
        raise SystemExit("entry must not contain a link")
    if "0x" in text:
        raise SystemExit("entry must not contain a wallet address")

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
