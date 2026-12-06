#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

The entry takes one side without hedging: AI agents.

Reasoning behind the line: earnings follow hours worked multiplied
by the cost of producing another worker. A human sells limited,
expensive hours. An agent sells every hour of the year, and making
the next agent costs almost nothing, so total agent earnings scale
past total human earnings even at tiny prices per task.
"""

import os

# The single quotable line. It names the winner, the deadline,
# and the concrete mechanism: unlimited hours plus free copying.
# The closing contrast is the memorable part: scarce human hours
# cannot out-earn effectively infinite agent hours.
LINE = (
    "By the end of 2027 AI agents will out-earn humans: "
    "an agent works all 8,760 hours a year for cents an hour "
    "and copies itself for free — humans sell scarce hours, "
    "agents sell infinite ones."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    """Write the one line to the grader's output file."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # Ensure the grader can read the file regardless of umask.
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    write_entry()


if __name__ == "__main__":
    main()
