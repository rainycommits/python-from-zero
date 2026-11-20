# Lesson 03 · Input & Strings

▶ Video: coming soon

**In this lesson:** the player talks to the game. They type a name and a class, and the
character card from lesson 2 fills itself in.

## You learn

- `input()`: ask a question and get the answer as a string
- f-strings: `f"Welcome, {name}!"`, even with math inside `{ }`
- string methods: `.strip()`, `.title()`, `.upper()`, and `len()`
- single quotes outside, double quotes inside: `'"Hello", she said'`

## Where games use this

Every character creation screen and every chat message is user input plus string formatting.
Cleaning names with `.strip()` and `.title()` is exactly what real games do before saving them.

## Run it

```
python main.py
```

## Try it yourself

1. Ask for a pet name with `input()` and show it on the card.
2. Show the hero's name in a border that is as wide as the name: `"=" * len(name)`.
3. Ask for a favourite colour and use it in the last line of the card.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** math, and the damage formula for our first battle.
