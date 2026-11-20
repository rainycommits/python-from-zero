# Lesson 07 · Random

▶ Video: coming soon

**In this lesson:** luck. Hits get a little spread and a chance to be critical, the enemy rolls
too, and a defeated slime drops loot from a loot table.

## You learn

- `import` and the `random` module
- `random.randint(a, b)`: a whole number from a to b
- `random.random()`: a number between 0 and 1, perfect for chances
- `random.choice([...])`: pick one item
- a loot table with a roll from 1 to 100
- the one-line if: `A if condition else B`

## Where games use this

Critical hits, damage spread and loot tables are everywhere. In online games these rolls happen
on the server, never on the player's computer, so nobody can cheat their luck.

## Run it

```
python main.py
```

Run it a few times: every battle is different.

## Try it yourself

1. Add a 1% "mythic" drop above the legendary one.
2. Give the slime its own 10% chance of a critical hit.
3. Print how many turns the battle took.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** lists, and an inventory for all that loot.
