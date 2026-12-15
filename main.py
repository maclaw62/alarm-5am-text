"""A 5 a.m. alarm clock text: it has seen the owner's dreams and
rates the snooze button as their most ambitious feature.
"""

import os

LINE = (
    "It's 5 a.m. — I've seen your dreams, and the snooze button "
    "is honestly the most ambitious thing in them."
)


def alarm_5am() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 106 characters, ends with a period


if __name__ == "__main__":
    alarm_5am()
