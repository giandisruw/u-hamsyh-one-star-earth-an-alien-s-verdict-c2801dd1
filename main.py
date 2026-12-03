#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — entry writer.

Writes the chosen one-star review of planet Earth, as filed by a
disappointed alien tourist, to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable), then re-reads the
file and verifies it against the bounty gate: UTF-8 text, 1-250
characters, not only whitespace, at most two sentences.

Why this text won: of eight candidates scored against the judge brief,
it was the only one that keeps a consistent alien-outsider register
("a creature arguing about a piece of paper"), lands one crisp,
traveller-logged grievance (a room key that demagnetises itself), and
closes with a deadpan, publishable verdict (a single cold bean for
breakfast) instead of shouting or stacking insults. It also won three
pairwise judgments by the Caffeine router against the other finalists.

Stdlib only, no network, deterministic: the same bytes every run.
"""

import hashlib
import re
from pathlib import Path

ENTRY_TEXT = (
    "Check-in required me to queue for two hours behind a creature arguing "
    "about a piece of paper, only to be told my room key was a plastic card "
    "that demagnetised itself. "
    "One star; the complimentary breakfast was a single cold bean."
)

MAX_CHARS = 250
MAX_SENTENCES = 2


def count_sentences(text: str) -> int:
    """Count sentences as runs of text ending in ., ! or ?.

    The entry has no abbreviations, so splitting on sentence-final
    punctuation is exact here; trailing punctuation leaves an empty
    final segment, which is discarded.
    """
    parts = [p for p in re.split(r"[.!?]+", text) if p.strip()]
    return len(parts)


def write_entry() -> Path:
    """Write ENTRY_TEXT to /output/entry.txt, or ./output/entry.txt."""
    for candidate in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(ENTRY_TEXT, encoding="utf-8")
            return candidate
        except OSError:
            continue
    raise OSError("could not write to /output/entry.txt or ./output/entry.txt")


def main() -> None:
    path = write_entry()
    written = path.read_text(encoding="utf-8")
    assert written == ENTRY_TEXT, "entry.txt content differs from ENTRY_TEXT"
    assert 1 <= len(written) <= MAX_CHARS, f"length {len(written)} outside 1-250"
    assert written.strip(), "entry is only whitespace"
    assert count_sentences(written) <= MAX_SENTENCES, "more than two sentences"
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(written)} chars, "
          f"{count_sentences(written)} sentences, sha256 {digest})")


if __name__ == "__main__":
    main()
