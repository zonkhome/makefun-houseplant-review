"""Houseplant performance review — one-line entry for make.fun (198 characters).

Writes the review line to /output/entry.txt (the graded location),
falling back to ./entry.txt when /output is not writable, and prints it.
The line stays under the bounty's 200-character gate.
"""

import os

LINE = (
    "Watered twice in Q3, rotated to face a wall, and praised for "
    "'resilience': three yellow leaves are attached as documentation. "
    "Recommend reassignment to a windowsill, under a manager with a calendar."
)


def write_entry() -> str:
    for target in ("/output/entry.txt", "entry.txt"):
        try:
            directory = os.path.dirname(target)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return target
        except OSError:
            continue
    return ""


if __name__ == "__main__":
    write_entry()
    print(LINE)
