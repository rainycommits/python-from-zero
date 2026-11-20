# Lesson 12 · Part 1 Final: A Text RPG

▶ Video: coming soon

**In this lesson:** no new syntax. Everything from lessons 1 to 11 comes together in one
complete game: a town, random battles, potions, levels, a shop, and a boss, the Storm Golem.

## What each lesson brings

| Lesson | Used here for |
|---|---|
| 01 print | the title screen and the card |
| 02 variables · 11 dictionaries | the hero, items and monsters as data |
| 03 input & strings | every choice the player makes |
| 04 math · 07 random | the damage formula, crits and spread |
| 05 if/else | menus, shop checks, win and lose |
| 06 while · 09 for | the battle loop, the town loop, the card |
| 08 lists | the inventory and the monster list |
| 10 functions | `battle()`, `shop()`, `level_up()`, `main()` |

## Where games use this

Data, systems as functions, and one main loop: that is the shape of real games, and of the
online RPG we build later in this series.

## Run it

```
python main.py
```

The story repeats because of `random.seed(4)`. Remove that line for a new adventure every time.

## Try it yourself

1. Add a new monster and a new item.
2. Make the boss heal itself once when its HP drops below 40.
3. Remove `random.seed(4)` and try to beat the game with your own choices.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next:** Part 2, classes and save files. Our RPG becomes a real, saveable project.
