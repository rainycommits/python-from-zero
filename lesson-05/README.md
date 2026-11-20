# Lesson 05 · If / Else

▶ Video: coming soon

**In this lesson:** the game makes decisions. Our hero picks a door, finds treasure or a slime,
and if health hits zero, the game over screen from lesson 1 comes back.

## You learn

- `if`, `elif`, `else` and why indentation matters
- comparisons: `==`, `!=`, `<`, `>`, `<=`, `>=`
- combining conditions: `and`, `or`, `not`
- cleaning the player's answer with `.strip().lower()` before checking it

## Where games use this

"Is health zero?", "Is the bag full?", "Is the level high enough for this quest?"
Every rule of a game, and every check an online game server makes, is an `if`.

## Run it

```
python main.py
```

## Try it yourself

1. Add a third door, `"middle"`, that leads to a shop.
2. Set `has_key = True` and open the chest.
3. Change `power` so the hero beats the slime.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** while loops and a turn-based battle.
