# Lesson 15 · Inheritance

▶ Video: coming soon

**In this lesson:** `Hero` and `Monster` shared a lot of code. Now one parent class,
`Character`, holds everything that can fight. `Hero`, `Monster` and a new `Boss` inherit from
it and only add what makes them different.

## You learn

- a parent class and child classes: `class Hero(Character):`
- `super().__init__(...)` to reuse the parent's setup
- overriding a method: the boss changes `take_hit()` (armor) and `attack()` (rage)
- calling the parent's version inside an override: `super().attack(target)`
- `isinstance()`: a `Boss` is also a `Monster` and a `Character`

## Where games use this

Game engines are built on inheritance: in Godot every node extends another node, and in Unity
every script extends `MonoBehaviour`. MMO code often has one `Entity` class that players, NPCs
and monsters all grow from.

## Run it

```
python main.py
```

The Storm Golem is still too strong. We fix that in the coming lessons with a town, a shop
and save files.

## Try it yourself

Make a `Mage` class that inherits from `Hero`. It has `mana`, and its attack is a spell that
costs 10 mana and ignores the boss's armor.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** errors. What happens when the player types something we did not expect?
