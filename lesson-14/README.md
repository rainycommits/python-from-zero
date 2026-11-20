# Lesson 14 · Objects Working Together

▶ Video: coming soon

**In this lesson:** monsters become objects too. A `Hero` object attacks a `Monster` object,
the monster hits back, and one `battle()` function fights any monster we give it.

## You learn

- a second class: `Monster`
- methods that take another object: `hero.attack(monster)`
- `__str__`: how an object looks when you print it
- a list of objects, and a loop that fights them one by one

## Where games use this

In a game, objects talk to each other all the time: a player hits a monster, a monster drops
an item, an item heals a player. On an MMO server, every attack is one object calling a method
on another.

## Run it

```
python main.py
```

The fights repeat because of `random.seed(14)`. Did you notice that `Hero` and `Monster` share
a lot of code? Next lesson fixes that.

## Try it yourself

The golem beats our hero. Give the hero `potions` and drink one when HP drops below 20.

Example answer: [`solution.py`](solution.py). It also peeks at next lesson's idea. Try first,
peek later.

**Next lesson:** inheritance. One parent class for everything that can fight.
