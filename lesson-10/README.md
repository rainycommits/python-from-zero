# Lesson 10 · Functions

▶ Video: coming soon

**In this lesson:** package code into functions. The damage formula, healing and the battle
itself become reusable functions, and a whole chapter of the game fits in a short `main()`.

## You learn

- `def` and calling a function
- parameters, and default values like `crit=1.0`
- `return` to send a value back
- docstrings to explain what a function does
- functions that call other functions
- a `main()` function for the game itself

## Where games use this

Every system in a game is a function: `attack()`, `heal()`, `save()`, `spawn()`.
In a game studio, people split work by functions and systems, so clean functions matter.

## Run it

```
python main.py
```

## Try it yourself

1. Write `def loot()` that returns a random item with `random.choice()`.
2. Call it after every battle and print what the hero found.
3. Give `battle()` a new parameter, `hero_power`, instead of the fixed 12.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** dictionaries, and a shop where gold buys items.
