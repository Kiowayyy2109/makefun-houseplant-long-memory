"""The Houseplant's Long Memory — make.fun entry.

One line: the note a neglected houseplant leaves for the person who
forgot to water it. Polite on the surface, cutting underneath, one
concrete detail of plant life, and it never explains itself.
"""

LINE = "The soil cracked on Thursday. I waited. You watered the other one first."


def write_entry(path="/output/entry.txt"):
    """Write the single line to the entry file, creating /output if needed."""
    import os

    # Scorer gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Refuse to write a line that
    # would fail the gate instead of shipping an invalid entry.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} characters; gate needs 1-200")
    if "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("line must be exactly one line with no edge whitespace")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return len(LINE)


if __name__ == "__main__":
    print(f"wrote {write_entry()} characters to /output/entry.txt")
