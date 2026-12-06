"""Quantum One-Liner Sprint -- make.fun entry.

The program writes exactly one funny line, at most 280 characters, to
/output/entry.txt: a joke about quantum physics, spoken in the voice of
someone who tried to run their love life on a quantum computer.

The joke was picked from the shortlist below for the sharpest turn of wit:
the observer effect (looking collapses the state) applied to dating, where
"every promising match collapsed the moment I looked at it" is both the
physics and the punchline, with nothing left over that the joke does not
need. The other candidates stay in the file as the record of the choice;
only the winner is ever printed or written out.
"""

import os

# Shortlist of candidate one-liners, all written for this entry. Only the
# entry at CHOSEN_INDEX is used; the rest document the selection.
CANDIDATES = [
    # Observer effect meets dating: the look itself collapses the match.
    "I ran my love life on a quantum computer: every promising match "
    "collapsed the moment I looked at it.",
    # Entanglement as a love language: instant feeling, no explanation.
    "My love language is entanglement: whatever you feel, I feel it "
    "instantly across the universe, and neither of us can explain it "
    "to our friends.",
    # Superposition as chronic indecision, in the machine's own voice.
    "I'm a quantum computer: I never make decisions, I just try every "
    "option at once and let the universe pick its favourite.",
    # The Turing test, passed and failed at the same time.
    "My quantum computer passed the Turing test and failed it at the "
    "same time. We're still waiting on the results. We will be forever.",
    # The restaurant problem: deciding in every universe at once.
    "I asked a quantum computer to pick a restaurant. It's been deciding "
    "since Tuesday, in every universe, and we're all still hungry.",
]

CHOSEN_INDEX = 0

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def pick_line() -> str:
    """Return the single chosen one-liner."""
    return CANDIDATES[CHOSEN_INDEX]


def main() -> None:
    line = pick_line()
    if not line or line != line.strip() or "\n" in line:
        raise ValueError("entry must be exactly one non-blank line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the 280 limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
