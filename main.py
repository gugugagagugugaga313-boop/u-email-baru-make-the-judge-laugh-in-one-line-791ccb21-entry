"""One-line joke entry for Make the Judge Laugh in One Line.

Writes a single funny line to /output/entry.txt, deterministically,
with no trailing newline so the file holds exactly the line itself.
"""
import os

LINE = "I asked the barista for something strong, so she handed me her resignation letter."


def main():
    # The gate allows 1 to 200 characters; fail loudly instead of
    # shipping a line that could never be judged.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
