"""Wi-Fi Router Confession V2.

Writes exactly one confession line to entry.txt in the output folder.
The line is fixed so every run is deterministic and byte-identical.
"""

import os

CONFESSION = (
    "312 times you've told your mother 'you're frozen' and blamed me; "
    "I die at 11:47 because she and I have talked, and one of us had to end it."
)


def validate(text):
    # Competition gate: UTF-8 text of 1 to 280 characters, one line.
    if not isinstance(text, str):
        raise TypeError("confession must be text")
    if not 1 <= len(text) <= 280:
        raise ValueError("line length outside 1..280 characters")
    if not text.strip():
        raise ValueError("line must not be blank")
    if text != text.strip():
        raise ValueError("line must not carry edge whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")
    return text


def output_path():
    # The harness sets MAKEFUN_OUTPUT_DIR=/output; fall back to the
    # current directory so the program also runs standalone.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(folder):
        folder = "."
    return os.path.join(folder, "entry.txt")


def main():
    validate(CONFESSION)
    path = output_path()
    payload = CONFESSION.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise IOError("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
