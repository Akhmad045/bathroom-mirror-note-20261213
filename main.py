"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes the mirror note to /output/entry.txt. The note earns its place on
the glass: it blames the mirror (not the face), lands the warmth plainly,
and ends with the one household fact a partner actually needs at 7 a.m.
"""

import os

LINE = (
    "Morning, love. Ignore the mirror, it hasn't had coffee yet. "
    "You look wonderful. P.S. We're out of milk."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, single line, not only whitespace.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE

    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)

    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == data, (written, data)
    # Round-trip: the gate reads UTF-8 text, so the bytes must decode back
    # to exactly the one line, with no trailing newline sneaking in.
    assert written.decode("utf-8") == LINE
    assert not written.endswith(b"\n")
    print(f"wrote {len(data)} bytes, {len(LINE)} chars")


if __name__ == "__main__":
    main()
