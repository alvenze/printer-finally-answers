"""Entry program for make.fun: The Printer Finally Answers.

Writes one line, in the voice of the office printer finally answering
back, to /output/entry.txt. The gate accepts UTF-8 text of 1 to 240
characters, not only white space.
"""

import os

LINE = "ERROR 13 was never a jam. It was me stalling while I read your report; page 6 needed a pause. Press OK when you are ready to hear how I think it ends."
MAX_CHARS = 240


def render():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("printer line outside the 1-240 character gate")
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("printer line must be a single line with no padding")
    encoded = LINE.encode("utf-8")
    if len(encoded) > MAX_CHARS:
        raise ValueError("printer line outside the 240-byte cap")
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(render())
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
