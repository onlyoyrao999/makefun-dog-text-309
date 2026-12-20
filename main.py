"""The Funniest Text Your Dog Would Send You.

Writes one line (1-160 chars) to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output).
"""

import os

LINE = 'human. the mailman came again. i barked professionally. also you left at 8 and it is now forever. bring chicken.'


def validate(line):
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(line))
    line.encode("utf-8")
    return line


def main():
    line = validate(LINE.strip())
    assert 1 <= len(line) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line.rstrip() + "\n")


if __name__ == "__main__":
    main()
