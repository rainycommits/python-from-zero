# Lesson 09 · For Loops

▶ Video: coming soon

**In this lesson:** loop over numbers and lists with `for`. Our hero fights wave after wave of
monsters, retreats when hurt, and gets a summary of every monster defeated.

## You learn

- `for` loops and `range()` with start, stop and step
- looping straight over a list: `for item in inventory`
- lists inside lists
- `enumerate()` to get a number and the item together
- loops inside loops
- `break` in a `for` loop
- padding text in f-strings: `{name:<6}`

## Where games use this

Every frame, a game loops over every monster, bullet and player to move and update them.
A game server does the same for every player in the world.

## Run it

```
python main.py
```

## Try it yourself

1. Drink a potion after every wave: `hp += 10`.
2. Never heal above 60 (hint: `min()` from lesson 4).
3. Add a fifth wave with a new monster type.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** functions, and cleaning up our code.
