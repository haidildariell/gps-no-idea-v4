"""GPS v4 — The GPS Has No Idea Where You Are.

Writes one spoken GPS line to /output/entry.txt. Deterministic,
stdlib only, no network, no subprocess.
"""

import os

def build_line():
    """Assemble the single spoken GPS line from its two beats.

    Beat one is the precise navigation instruction; beat two is the
    concrete lost-world image that carries the joke.
    """
    instruction = (
        "At the next roundabout, take the third exit toward Elm Street,"
    )
    image = (
        " where a tortoise is parallel parking a shopping cart "
        "with remarkable confidence."
    )
    return instruction + image


LINE = build_line()

MIN_LEN = 1
MAX_LEN = 200


def validate(line):
    """Check the entry fits the competition's 1-200 character gate."""
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError("entry length %d outside %d-%d" % (len(line), MIN_LEN, MAX_LEN))
    return line


def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
