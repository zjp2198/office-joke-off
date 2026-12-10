"""The One-Sentence Office Joke-Off — writes one office joke to /output/entry.txt.

The joke: an employee puts the office's most passive-aggressive phrase,
"per my last email", into their will, so their family knows they meant it
the first time. One sentence, 82 characters. The setup is a will (a place
for final words); the turn is that the most final-sounding office phrase
is the one people use to say "I already told you" — funny because it is
exactly what that phrase is for, and it lands in one read with no padding.
Verified: 82 characters, one sentence, no trailing newline in /output/entry.txt.
"""

import os

LINE = "I put 'per my last email' in my will so my family knows I meant it the first time."

# The gate is checked here too, so a bad line fails loudly instead of silently.
# Gate: /output/entry.txt must be UTF-8 text of 1-199 characters, not only
# whitespace; the brief asks for exactly one sentence under 200 characters.
# A sentence is counted by its terminal punctuation, so an abbreviation
# with an internal period could never silently pass as "one sentence".
TERMINATORS = ".!?"


def count_sentences(text: str) -> int:
    return sum(1 for ch in text if ch in TERMINATORS)


assert 1 <= len(LINE) <= 199 and LINE.strip(), "entry must be 1-199 non-blank characters"
assert count_sentences(LINE) == 1 and LINE[-1] in TERMINATORS, "entry must be exactly one sentence"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # No trailing newline: the file holds exactly the line, nothing more.
    print(f"Wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
