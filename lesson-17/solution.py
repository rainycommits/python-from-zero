# Try it yourself: an example answer for lesson 17
# Save slots, and a list of beaten monsters inside the save.
import json
from pathlib import Path


def save(slot, data):
    path = Path(f"save_{slot}.json")
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Slot {slot} saved.")


def load(slot):
    try:
        return json.loads(Path(f"save_{slot}.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None


save(1, {"name": "Rain", "level": 3, "beaten": ["slime", "bat", "golem"]})
save(2, {"name": "Mist", "level": 1, "beaten": []})

for slot in (1, 2, 3):
    data = load(slot)
    if data is None:
        print(f"Slot {slot}: empty")
    else:
        beaten = ", ".join(data["beaten"]) or "nothing yet"
        print(f"Slot {slot}: {data['name']}, level {data['level']}, beat {beaten}")

for slot in (1, 2):
    Path(f"save_{slot}.json").unlink()    # clean up after the example
