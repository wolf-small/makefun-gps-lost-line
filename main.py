#!/usr/bin/env python3
"""A GPS unit speaks to a driver who is completely lost.

Writes exactly one line of dialogue to entry.txt.
"""

import os

LINE = "In 200 metres, turn left \u2014 and if that turns out to be a river, I will simply pretend this was always part of the plan."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must be 1-200 chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    assert len(data) <= 200, "line must be 1-200 UTF-8 bytes"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Verify the file round-trips exactly: one line, no trailing newline.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt content mismatch"


if __name__ == "__main__":
    main()
