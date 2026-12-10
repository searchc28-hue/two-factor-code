"""Two-Factor Code entry: the late code speaks for itself.

Writes one line (max 199 chars) to /output/entry.txt.
"""

import os

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"

# Tournament winner: the security-by-failure twist beat the apology drafts
# on comic timing, economy, and the sting of recognition.
LINE = (
    "I was sent to secure your account, and I did: nobody got in, "
    "including you. You're welcome. — 739204"
)


def build_entry() -> str:
    """Return the final line, validated against the bounty gate."""
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    return LINE


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    write_entry()
