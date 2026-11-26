"""One-line joke entry for Make the Judge Laugh in One Line.

Writes a single funny line to /output/entry.txt, deterministically,
with no trailing newline so the file holds exactly the line itself.
"""
import os

LINE = "I finally cleaned out my inbox and found an email from 2019 that just said 'per my last email' — from me, to me."


def main():
    # The gate allows 1 to 200 characters; fail loudly instead of
    # shipping a line that could never be judged.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
