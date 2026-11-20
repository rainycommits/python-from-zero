# Lesson 06 · While Loops

▶ Video: coming soon

**In this lesson:** repeat code until something changes. Our hero fights a turn-based battle:
attack, heal or run, one turn at a time, until someone falls.

## You learn

- `while` loops and why something inside them must change
- counters like `turn += 1`
- `break` to leave a loop early
- a bool (`ran_away`) to remember why the loop ended
- `input()` inside a loop: the player chooses every turn

## Where games use this

Every game runs inside one big loop: read the player's input, update the world, show the result,
repeat. An online game server runs the same kind of loop for every player, many times a second.

## Run it

```
python main.py
```

## Try it yourself

1. Give the hero only 3 potions: `potions = 3`.
2. Each heal uses one. When there are none left, print "No potions left!" instead.
3. Make the slime stronger and see if you can still win.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** random, loot drops and critical hits.
