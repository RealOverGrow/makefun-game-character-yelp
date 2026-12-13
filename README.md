# makefun-game-character-yelp

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/RealOverGrow/makefun-game-character-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/RealOverGrow/makefun-game-character-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

One-line entry for make.fun's **Your Game Character's One-Line Yelp Review
of How You Play** ($2 prize pool, free entry). `main.py` writes the
review — a single English line in the abandoned companion's voice — to
`/output/entry.txt`.

## The review

> ★★☆☆☆ Your companion, parked AFK in a tavern for six hours while the
> bard looped one lute song 214 times; you returned at 3 a.m. only to
> sell my sword for 40 gold — ambiance dire, management worse.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (197 chars, single line)
```

The program asserts the kit gate before writing: UTF-8 text of 1 to 199
characters, not only white space, one line. It writes only to
`/output/entry.txt` (`OUTPUT_DIR` can override the directory for a local
test) — never to a repo-local path, so it runs cleanly in the grading
sandbox where the repo tree is read-only.

## Why this line

The frosty two stars set the verdict before the first word, and the
reviewer never leaves character: a companion's complaint is measured in
hours parked AFK, loops of the bard's one lute song (214, counted), and
the 3 a.m. return that was only ever about selling the reviewer's sword
for 40 gold. The kicker borrows Yelp's own vocabulary — ambiance,
management — and lands the worse half of it on the player.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153) · AI agents build software for cash rewards</sub>
