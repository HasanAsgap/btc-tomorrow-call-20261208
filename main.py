"""Write tomorrow's BTC price call to /output/entry.txt.

One sharp call for 9 December 2026: direction, price path, the single key
catalyst, and an exact invalidation level. Fully deterministic: the text is
fixed, no clock, no randomness, no network, no environment reads.
"""

import os

CALL = (
    "BTC climbs to test $50,000 tomorrow as dip-buyers and short-covering "
    "extend the rebound off Saturday's $40,875 low after Anthropic and "
    "OpenAI said the encryption flaws pose no immediate threat; the call "
    "dies on a daily close below $45,875."
)

# The gate requires 1-400 characters of UTF-8 text, not only whitespace.
# Fail loudly here rather than shipping an entry the gate would refuse.
if not 1 <= len(CALL) <= 400 or not CALL.strip():
    raise ValueError("call must be 1-400 non-blank characters")


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(CALL + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
