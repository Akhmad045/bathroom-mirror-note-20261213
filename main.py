"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes the mirror note to /output/entry.txt.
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
    print(f"wrote {len(data)} bytes, {len(LINE)} chars")


if __name__ == "__main__":
    main()
