"""One Emoji, One Dream Vacation.

Writes exactly one emoji to /output/entry.txt: a volcano, the dream trip
in a single picture. Black sand, lava glow, an island rising out of the sea.
No words, no extra bytes, no randomness, no clock.
"""

import os

EMOJI = "\U0001F30B"  # VOLCANO, one codepoint, 4 bytes UTF-8

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    # Guard the gate before writing: exactly one character, no whitespace.
    assert len(EMOJI) == 1, "entry must be exactly one emoji"
    assert EMOJI.strip() == EMOJI, "entry must not be only whitespace"
    assert len(EMOJI.encode("utf-8")) == 4, "entry must stay 4 bytes"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)
    # Verify what landed on disk, so a bad write never ships silently.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        assert handle.read() == EMOJI, "entry.txt does not hold the emoji"


if __name__ == "__main__":
    main()
