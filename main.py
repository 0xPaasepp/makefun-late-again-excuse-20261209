"""Late Again: The One-Line Excuse-Off.

Writes a single excuse for arriving late to /output/entry.txt
and prints it to stdout.

The line is built for the judge's brief: laugh first, believability
second, fresh and specific, no stock traffic/alarm/bus line. The
excuse is a real thing that could happen (an elevator breaking down),
twisted by one sharp, specific surprise (a fellow passenger eating a
whole rotisserie chicken) and a confessional kicker that sounds like
something a real person would actually admit out loud.
"""

import os

LINE = (
    "My elevator broke down between floors with a man eating a whole "
    "rotisserie chicken, and honestly, I stayed to watch."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("line must be 1 to 140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line, no line breaks allowed")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("line must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()
