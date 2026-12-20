"""If the dog could text: a field report from the front window."""

import os

LINE = "human. the mailman came again. i barked professionally. also you left at 8 and it is now forever. bring chicken."
MAX_LEN = 160


def sanity(line):
    problems = []
    if not line.strip():
        problems.append("the dog said nothing")
    if "\n" in line or "\r" in line:
        problems.append("contains a newline")
    if len(line) > MAX_LEN:
        problems.append(f"{len(line)} chars over the {MAX_LEN} cap")
    if problems:
        raise ValueError("; ".join(problems))
    return len(line)


def write_entry():
    sanity(LINE)
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
