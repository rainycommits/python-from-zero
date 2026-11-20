# Lesson 13 · Classes

▶ Video: coming soon

**In this lesson:** turn the hero dictionary into a class. One `Hero` class can make as many
heroes as we want, and each hero carries its own actions: `take_hit()`, `heal()`, `show_card()`.

## You learn

- `class` and creating objects: `rain = Hero("Rain", 60, 12)`
- `__init__` and `self`: every object keeps its own data
- attributes (`self.hp`) and methods (`def heal(self, amount)`)
- one class, many objects

## Where games use this

Every player, monster, item and bullet in a game engine is an object made from a class. In
Godot and Unity (C#) you write classes all day, and this is the same idea.

## Run it

```
python main.py
```

## Try it yourself

1. Give the hero `mana`.
2. Write `cast(spell, cost)`: it spends mana, or says the hero is out of mana.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** monsters become objects too, and objects start working together.
