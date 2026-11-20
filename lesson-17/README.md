# Lesson 17 · Save Files with JSON

▶ Video: coming soon

**In this lesson:** the hero survives closing the game. Choosing "save & quit" writes the hero
to `save.json`, and the next time you start the game, it loads that file and says welcome back.

## You learn

- `with open(...)` to read and write files safely
- `json.dump()` and `json.load()`: Python data to text and back
- `to_dict()` and a `@classmethod` `from_dict()`: turning an object into data and back
- `setattr()` to set attributes in a loop
- `FileNotFoundError` on the first run, `json.JSONDecodeError` for a broken file

## Where games use this

JSON is everywhere in games: save files, settings, item and quest data, and the messages a
game client and a game server send each other. Turning an object into data and back is called
serialization, and every online game does it thousands of times per second.

## Run it

```
python main.py
```

Play a little, choose `4` to save and quit, then run it again. Open `save.json` in your editor
and look inside. (It is in `.gitignore`, so it is never committed.)

## Try it yourself

1. Add save slots: `save_1.json`, `save_2.json`.
2. Keep a list of beaten monsters inside the save.

Example answer: [`solution.py`](solution.py). Try first, peek later.

**Next lesson:** modules. Our file is getting long, so we split it into several files.
