#!/usr/bin/env python3
"""Write one funny excuse for dozing off in a meeting.

The entry is a single clean line, short enough to blurt out the
moment someone wakes up and realises the whole room is looking.
"""

import os

# Draft pool kept while choosing the final line. Each candidate had
# to work as a spoken excuse first and as a joke second: a sharp
# little twist, no setup to explain, and nothing a real worker
# would be embarrassed to say in front of a manager.
CANDIDATES = [
    "Sorry, I nodded off while agreeing with you — technically, "
    "I'm still your most supportive employee.",
    "Sorry, my brain saw slide forty and quietly filed for divorce.",
    "I was not asleep, I was resting my eyes so they would not "
    "roll during the budget slide.",
    "Forgive me, that was a silent protest against the 7 a.m. invite.",
]


def choose_line():
    """Return the strongest candidate.

    The winner turns the evidence against the sleeper - the
    nodding head - into proof of loyalty, which is exactly the
    kind of shameless reframe a caught dozer would attempt.
    """
    return CANDIDATES[0]


def validate(line):
    """Check the gate rules before writing anything.

    One line only, real characters rather than whitespace, and
    inside the 160-character limit the brief sets. Failing loudly
    here beats handing the judge an invalid entry.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, limit is 160")
    line.encode("utf-8")
    return line


def main():
    line = validate(choose_line())
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
