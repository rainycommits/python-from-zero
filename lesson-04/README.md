# Lesson 04 · Math

▶ Video: coming soon

**In this lesson:** numbers that matter. We build the damage formula for our hero and a damage
table for three weapons against two enemies.

## You learn

- `+ - * /` and why `/` always gives a float
- `//` (whole division), `%` (remainder) and `**` (power)
- limits: `max(0, ...)` as a floor, `min(100, ...)` as a cap
- `round()` and `int()`
- several variables in one line: `a, b = 1, 2`
- `print(..., end="")` to stay on the same line

## Where games use this

Every hit in an online game runs a formula like this on the server: attack, armor, critical
hits, limits. Balancing these numbers so the game feels fair is a real job in game studios.

## Run it

```
python main.py
```

## Try it yourself

1. Add a fire spell: `fire = 10`.
2. The golem resists fire: it only takes half, `fire // 2`.
3. Add a row for the fire spell to the table.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** if / else, our hero makes a choice.
