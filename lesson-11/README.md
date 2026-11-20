# Lesson 11 · Dictionaries

▶ Video: coming soon

**In this lesson:** store values by name. The hero becomes a dictionary, and the neon market
sells items from a small item database where every item has its own stats.

## You learn

- dictionaries with `{ key: value }` and lookups like `hero["gold"]`
- adding and changing keys
- `.get()` with a default, and `in`
- `.items()` to loop over keys and values
- dictionaries inside a dictionary: an item database
- padding numbers to the right: `{price:>3}`
- looping over a copy of a list: `inventory[:]`

## Where games use this

Games keep every item, monster and player save in key-value data like this. In Part 2 we save
it to a JSON file, which is exactly how many games and game servers store their data.

## Run it

```
python main.py
```

## Try it yourself

1. Add a "storm bow" with `power: 9` and `price: 60`.
2. Write `sell(name)` that removes the item and gives back half its price.
3. Show the hero's card before and after shopping.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** the Part 1 final, everything together in one text RPG.
