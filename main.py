"""Ambiance Dire, Management Worse.

One-line entry for make.fun's "Your Game Character's One-Line Yelp Review
of How You Play" bounty. The reviewer is the player's own companion,
parked AFK in a tavern for six hours of one looping lute song, and the
review is frosty two stars: the ambiance was dire, but management — the
player who came back at 3 a.m. only to sell the reviewer's sword for
40 gold — was worse.
"""

import os

# The review, in the companion's own voice. One line, English, 197 of the
# 199 characters the gate allows: a star-rating opening, one concrete
# habit (being left AFK), a counted escalation (214 loops of the bard's
# song), and a Yelp-native kicker that lands on the player.
LINE = (
    "★★☆☆☆ Your companion, parked AFK in a tavern for six hours while "
    "the bard looped one lute song 214 times; you returned at 3 a.m. "
    "only to sell my sword for 40 gold — ambiance dire, management worse."
)


def check_gate(line: str) -> None:
    """Assert the kit gate before anything is written.

    Kit gate, verbatim: /output/entry.txt must be UTF-8 text of 1 to 199
    characters, not only white space. The brief adds: one line, English.
    So the text must be non-empty, not only white space, a single line
    with no newline characters, and no longer than 199 characters.
    """
    assert line.strip(), "entry must not be empty or only white space"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 199, f"entry is {len(line)} chars, gate is 1-199"
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    check_gate(LINE)
    # Write ONLY under /output (OUTPUT_DIR may override it for a local
    # test). The grading sandbox mounts the repo tree read-only, so a
    # repo-local output path would raise PermissionError there even
    # though it runs fine on a developer machine.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {out_path}: {len(LINE)} chars, single line")


if __name__ == "__main__":
    main()
