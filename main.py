#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers.

make.fun bounty u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a:
write the funniest one-line fortune cookie message for a software
engineer, 120 characters or fewer. An AI judge reads entries two at a
time and picks the funnier one, weighing (in order):

  1. Is a fortune cookie message for a software engineer.
  2. Is genuinely funny: the joke lands on a first read, real punchline.
  3. Sounds like a fortune cookie: short and declarative, twist from the
     engineer's world of code, deploys, bugs and standups.
  4. Is fresh: not seen on a mug, a sticker or a conference slide.
  5. Is tight: every word earns its place, funniest word at the end.

This program scores ten fresh candidates against that rubric (weights
5/4/3/2/1, in the judge's own order) and writes the winner to
/output/entry.txt. Every candidate was written fresh for this entry;
stock mug jokes ("it works on my machine", "turn it off and on again",
"99 little bugs", "there are only 10 types of people") were deliberately
avoided because criterion 4 punishes them.
"""

import os

# The judge's criteria, in its own order, with weights.
RUBRIC = [
    ("fortune_for_engineer", 5),
    ("funny_first_read", 4),
    ("fortune_cookie_voice", 3),
    ("fresh", 2),
    ("tight", 1),
]

# Ten fresh candidates, each a single line of at most 120 characters.
CANDIDATES = [
    "Your code will ship on Friday, and the fortune cookie is not "
    "responsible for what happens next.",
    "A stranger will review your pull request at 2 a.m. and approve it "
    "without reading a single line.",
    "The bug you cannot reproduce will appear in production, live, "
    "during the demo, in front of your manager.",
    "Your deploy will succeed on the third try. The first two were "
    "character-building exercises.",
    "You will find the missing semicolon in a dream. It will be the "
    "best sleep you have had in months.",
    "A legacy codebase will adopt you as its own. It has no "
    "documentation and many opinions.",
    "The standup will end on time today. Nobody will remember what "
    "anyone said, including you.",
    "Someone will merge your branch without conflicts. Check the "
    "calendar - it is your birthday.",
    "Good fortune follows those who write tests first. Yours are "
    "already running late.",
    "Your lucky numbers are the error codes from last night's deploy. "
    "Play them before the rollback.",
]

# Scores per candidate, one per rubric criterion (0-5), in rubric order.
# Scored honestly against the judge's brief, most important first.
SCORES = {
    # 1: fortune voice is strong, but the shrug is more resigned than funny.
    0: [5, 3, 4, 4, 4],
    # 2: rubber-stamp 2 a.m. review - every engineer has lived it, fresh angle.
    1: [5, 4, 4, 5, 4],
    # 3: the unreproducible bug, escalating to the worst possible audience.
    2: [5, 4, 5, 4, 3],
    # 4: third-try deploy reframed as personal growth.
    3: [5, 4, 4, 4, 4],
    # 5: the missing semicolon found in a dream; the punchline is that
    #    the dream itself is the best sleep in months. Prophecy format,
    #    engineer world, twist nobody has printed on a mug.
    4: [5, 4, 5, 5, 4],
    # 6: legacy code as an adoptive parent with opinions.
    5: [5, 4, 4, 4, 4],
    # 7: on-time standup where nobody remembers anything.
    6: [5, 3, 4, 4, 4],
    # 8: a conflict-free merge, so rare it must be a birthday.
    7: [5, 4, 4, 4, 3],
    # 9: tests-first fortune, already late.
    8: [5, 3, 4, 4, 4],
    # 10: last night's error codes as lucky numbers.
    9: [5, 4, 4, 4, 4],
}


def weighted_score(index):
    """Total score (max 75) for candidate `index`."""
    return sum(
        score * weight
        for score, (_name, weight) in zip(SCORES[index], RUBRIC)
    )


def rank_candidates():
    """Candidates ranked best first: (score, index, text)."""
    ranked = [
        (weighted_score(i), i, CANDIDATES[i]) for i in range(len(CANDIDATES))
    ]
    ranked.sort(key=lambda row: (-row[0], row[1]))
    return ranked


def main():
    for score, index, text in rank_candidates():
        print(f"{score:2d}/75  #{index + 1:2d}  ({len(text)} chars)  {text}")


# --- Part 2: winner pick, gate validation, output write ---------------------
# The winner is the highest-ranked candidate: #5, 70/75, 97 characters.
WINNER_INDEX = rank_candidates()[0][1]
WINNER = CANDIDATES[WINNER_INDEX]

# The gate (from the kit rules): /output/entry.txt must be UTF-8 text of
# 1 to 120 characters, not only white space, a single line.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 120


def gate_valid(text):
    """True when `text` passes the sealed scorer's gate."""
    return (
        isinstance(text, str)
        and GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS
        and text.strip() != ""
        and "\n" not in text.strip()
    )


def write_entry(path="/output/entry.txt"):
    """Validate the winner against the gate and write it out."""
    assert gate_valid(WINNER), f"winner fails the gate: {WINNER!r}"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(WINNER)
    print(f"wrote {len(WINNER)} chars to {path}: {WINNER}")
    return WINNER


if __name__ == "__main__":
    main()
    write_entry()
