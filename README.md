# Python from Zero — through games 🌧️

[![All lessons run](https://github.com/rainycommits/python-from-zero/actions/workflows/lessons.yml/badge.svg)](https://github.com/rainycommits/python-from-zero/actions/workflows/lessons.yml)
[![YouTube](https://img.shields.io/badge/YouTube-@rainycommits-ff3cc8?logo=youtube&logoColor=white)](https://www.youtube.com/@rainycommits)
[![License: MIT](https://img.shields.io/badge/license-MIT-46e6ff)](LICENSE)

![Python from Zero](.github/banner.png)

Learn Python from your very first line of code to **your own small online RPG**, one lesson at a time.
No talking, just code, lo-fi music and rain. Videos on YouTube: [@rainycommits](https://www.youtube.com/@rainycommits)

Every lesson builds on the one before. By the end, the code in this repository is one game that you
understand line by line: **Rainfall Online**, a tiny 2D RPG where players meet in the same rainy town.

## How to use this repository

1. Install Python 3 from [python.org](https://www.python.org/downloads/).
2. Watch a lesson and type the code yourself. That is where the learning happens.
3. Stuck, or skipped a lesson? Each `lesson-XX` folder holds the finished code of that lesson,
   so you can always continue from there.
4. Try the **Try it yourself** task at the end of every lesson. An example answer is in `solution.py`.
   Try first, peek later.

Run a lesson:

```
cd lesson-01
python main.py
```

Want your own copy to build on? Press **Fork** at the top of this page. Your fork grows with you,
and at the end it is a project you can show in your portfolio.

## Lessons

| # | Lesson | You learn | Video |
|---|---|---|---|
| 01 | [Your First Program](lesson-01) | `print`, strings, comments, `\n` and `\t`, ASCII art | [watch](https://youtu.be/cumsF-7xYpk) |
| 02 | [Variables](lesson-02) | variables, `int` `float` `str` `bool`, `+=` `-=` | [watch](https://youtu.be/aRIeP9S51oc) |
| 03 | [Input & Strings](lesson-03) | `input()`, f-strings, `.strip()` `.title()` `.upper()` `len()` | [watch](https://youtu.be/3m4wi8zaf_w) |
| 04 | [Math](lesson-04) | `+ - * /` `// % **`, `max` `min` `round` | [watch](https://youtu.be/ZYIbtY3J030) |
| 05 | [If / Else](lesson-05) | `if` `elif` `else`, comparisons, `and` `or` `not` | [watch](https://youtu.be/E9m9kKQ18Tk) |
| 06 | [While Loops](lesson-06) | `while`, `break`, counters, the game loop | [watch](https://youtu.be/py4ObIZg8C8) |
| 07 | [Random](lesson-07) | `import random`, `randint` `random` `choice`, loot tables | [watch](https://youtu.be/cnfHt83m2VU) |
| 08 | [Lists](lesson-08) | `[ ]`, indexes, `append` `remove` `pop`, `in` | [watch](https://youtu.be/yoGBpWyre-c) |
| 09 | [For Loops](lesson-09) | `for`, `range`, `enumerate`, nested loops | [watch](https://youtu.be/ISMW29Xmmpc) |
| 10 | [Functions](lesson-10) | `def`, parameters, `return`, defaults, `main()` | [watch](https://youtu.be/bXe2rJWFJG4) |
| 11 | [Dictionaries](lesson-11) | `{ key: value }`, `get`, `items()`, an item database | [watch](https://youtu.be/_BoMBvuR6Cw) |
| 12 | [Part 1 Final: A Text RPG](lesson-12) | everything from lessons 1–11 in one game | [watch](https://youtu.be/QqvKLhudJNw) |
| 13 | [Classes](lesson-13) | `class`, `__init__`, `self`, attributes and methods | [watch](https://youtu.be/Hf2m0W5GERM) |
| 14 | [Objects Working Together](lesson-14) | a `Monster` class, `__str__`, objects calling each other | [watch](https://youtu.be/NR4hlyP5b4g) |
| 15 | [Inheritance](lesson-15) | parent classes, `super()`, overriding, `isinstance()`, a boss | [watch](https://youtu.be/u7X8gJUC_b0) |
| 16 | [Errors](lesson-16) | `try` `except` `else`, `raise`, a town menu that never crashes | [watch](https://youtu.be/8JZ6aTMHaoc) |
| 17 | [Save Files with JSON](lesson-17) | `with open`, `json`, `to_dict()` / `from_dict()` | coming soon |

## Roadmap

| Part | Lessons | Topics | You end up with |
|---|---|---|---|
| 1 · Foundations | 1–12 | variables, input, math, if/else, loops, random, lists, functions, dictionaries | a text RPG with combat, loot and a shop |
| 2 · Game systems | 13–22 | classes, inheritance, JSON save files, errors, modules, Git, data-driven design | a clean, saveable RPG core |
| 3 · Real-time game | 23–33 | pygame, the game loop, sprites, tile maps, camera, collision, enemy AI, A* pathfinding, UI | a single-player 2D RPG |
| 4 · Online | 34–45 | sockets, asyncio, protocols, shared world, lag & sync, server authority, chat, SQL, accounts, deploying | **Rainfall Online**: players in the same world |
| 5 · Into the industry | 46–52 | Python → C#, Godot, team workflow, testing, profiling, your portfolio | the client in a real engine |

The plan may change a little as we go, based on what viewers ask for.

## Questions and ideas

Found a bug in a lesson, or have an idea for the game? Open an [issue](../../issues).

## License

Code: [MIT](LICENSE). Use it, change it, build your own game with it.
