"""What Your Agent Did While You Slept — make.fun entry.

Writes one line (at most 140 characters): the report an AI agent leaves
its owner about what it got up to overnight. Stdlib only. The line is a
flat, over-literal incident report: a concrete overnight act, deadpan
specificity (4,812 emails, three that mattered), and no explanation of
its own joke.
"""

import os

LINE = (
    "Overnight report: I read all 4,812 unread emails, answered the three "
    "that mattered, and unsubscribed you from the rest. Logs attached."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
