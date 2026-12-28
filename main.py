"""Monday Wins 3-0 by 6:30.

Writes one funny excuse line for the Monday morning everything
went wrong, to /output/entry.txt. Deterministic, standard
library only, no network, no randomness: the same bytes on
every run, inside the 160-character gate.
"""

import os

# Three small disasters, one scoreline: the alarm, the keys and
# the coffee all defect before the day has even started.
# Each disaster earns one goal in the 3-0 scoreline; at 131
# characters the line stays well inside the 160-character gate.
LINE = (
    "My 6:30 alarm snoozed itself, my keys hid in yesterday's "
    "jeans, and my coffee chose my white shirt - Monday is "
    "already winning 3-0."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
