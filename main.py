"""Quick Fix, Three Days Later: writes one status line to /output/entry.txt.

Mechanism: "quick fix" and "3-day rewrite" set up the gap in the first clause. QA then
closes the bug with the stock tracker verdict "Cannot reproduce", which is true because
the rewrite removed the app itself. The agent reports this as good news.

Pure stdlib. Set ENTRY_OUTPUT to write somewhere else. Output is UTF-8, no newline.
"""
import os

LINE = 'Quick fix shipped after a 3-day rewrite! QA closed the bug: "Cannot reproduce. App not found."'


MAX_CHARS = 280


def validate(line):
    """Return line if it is a legal entry: 1-280 chars, one line, no edge whitespace."""
    if not isinstance(line, str) or not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be a 1-280 character string")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("entry must be a single line with no edge whitespace")
    return line


def output_path(env=None):
    """Resolve the target file: ENTRY_OUTPUT wins, else /output/entry.txt."""
    env = os.environ if env is None else env
    return env.get("ENTRY_OUTPUT") or "/output/entry.txt"


def main():
    path = output_path()
    line = validate(LINE)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
