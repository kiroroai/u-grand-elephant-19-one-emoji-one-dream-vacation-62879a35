"""One Emoji, One Dream Vacation.

Writes exactly one emoji to /output/entry.txt: a national park valley,
the dream trip in a single picture. Pine forest, a river, cliffs in the
distance, a trail through Yellowstone, Banff, or Yosemite. No words,
no extra bytes, no randomness, no clock.
"""

import os

EMOJI = "\U0001F3DE\uFE0F"  # NATIONAL PARK + VS16, 2 chars, 7 bytes UTF-8

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    # Guard the gate before writing: the emoji plus its variation selector,
    # no whitespace, no extra bytes.
    assert len(EMOJI) == 2, "entry must be the emoji plus VS16"
    assert EMOJI.strip() == EMOJI, "entry must not be only whitespace"
    assert len(EMOJI.encode("utf-8")) == 7, "entry must stay 7 bytes"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)
    # Verify what landed on disk, so a bad write never ships silently.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        assert handle.read() == EMOJI, "entry.txt does not hold the emoji"


if __name__ == "__main__":
    main()
