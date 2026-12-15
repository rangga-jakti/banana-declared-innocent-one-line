"""Write one line: the funniest reason for running late today.

The self-checkout accused the narrator of stealing one banana, a
supervisor reviewed 14 minutes of footage, and the banana was
declared innocent.
"""

import os

LINE = (
    "The self-checkout accused me of stealing one banana, summoned a "
    "supervisor, and after 14 minutes of footage, the banana was "
    "declared innocent."
)


def check_line(line: str) -> str:
    """Return the line unchanged if it fits the 1 to 200 character gate."""
    if not 1 <= len(line) <= 200 or not line.strip():
        raise ValueError("line must be 1 to 200 characters, not only space")
    return line


def main() -> None:
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
