"""Write one funny excuse for a late reply to /output/entry.txt."""

import os

LINE = (
    "Sorry for the late reply — I read this holding groceries, "
    "answered with my eyebrows, and forgot eyebrows don't have a send button."
)

MAX_CHARACTERS = 160


def output_path():
    """The grader reads /output/entry.txt; fall back locally if needed."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    assert "\n" not in LINE, "the excuse must be a single line"
    assert LINE == LINE.strip(), "no leading or trailing whitespace"
    assert 0 < len(LINE) <= MAX_CHARACTERS, "line must fit the character cap"

    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE + "\n", "the file must hold exactly the one line"
    print(LINE)


if __name__ == "__main__":
    main()
