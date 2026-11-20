# Lesson 16 · Errors

▶ Video: coming soon

**In this lesson:** the game gets a town menu, and the player can type anything: words instead
of numbers, items the shop does not sell, more than they can pay for. Instead of crashing, the
game catches each error and explains it.

## You learn

- reading a traceback: the error type and the line it came from
- `try` / `except ValueError` when `int()` gets text
- `except KeyError` for a missing dictionary key
- `raise ValueError("...")` in your own code, and `except ... as error`
- `else` after `try`: runs only when nothing went wrong
- `EOFError` and `KeyboardInterrupt`: when the input stops or the player presses Ctrl+C

## Where games use this

A game server gets messages from thousands of players, and some are broken or even made to
cheat. A good server checks every message and handles the error instead of crashing for
everyone. This is the first step of that habit.

## Run it

```
python main.py
```

Try typing `fight`, `7`, `shield` or `many` and see what happens.

## Try it yourself

Add an inn to the town. `rest(price)` raises a `ValueError` when the hero is at full HP or has
too little gold. Catch it, and use `finally` for a goodbye line that always prints.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** save files. Close the game, open it again, and the hero is still there.
