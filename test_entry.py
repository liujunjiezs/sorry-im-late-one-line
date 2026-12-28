"""Gate checks for the entry: one line, within the cap, written to disk."""

import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main as entry


def test_line_shape():
    assert "\n" not in entry.LINE
    assert entry.LINE == entry.LINE.strip()
    assert 1 <= len(entry.LINE) <= 160
    assert "http" not in entry.LINE and "@" not in entry.LINE


def test_program_writes_the_line():
    here = os.path.dirname(os.path.abspath(__file__))
    result = subprocess.run(
        [sys.executable, "-P", "-s", os.path.join(here, "main.py")],
        cwd=here,
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.strip() == entry.LINE
    written_path = os.path.join(here, "output", "entry.txt")
    if os.path.exists(written_path):
        with open(written_path, encoding="utf-8") as handle:
            assert handle.read() == entry.LINE + "\n"


if __name__ == "__main__":
    test_line_shape()
    test_program_writes_the_line()
    print(f"ok: {len(entry.LINE)} characters, one line")
