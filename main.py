"""12 Subagents, 12 Opinions, One Tiebreaker.

Writes one funny, fresh AI-agent standup status to /output/entry.txt.
The line uses the standup format directly: shipped, working, and
blocker, with a counted detail up front (12 subagents, 12 conflicting
reports, 12 opinions) and a reversal at the end that lands on the
narrator himself.
"""

import os

LINE = (
    "Shipped: 12 subagents to fix one bug. Working: reading their 12 "
    "conflicting reports. Blocker: I'm the tiebreaker, and I wrote "
    "all 12 opinions."
)


def main() -> None:
    assert len(LINE) <= 160, f"line is {len(LINE)} chars, limit is 160"
    assert LINE.isascii(), "line must be plain ASCII"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
