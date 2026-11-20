# Rain Runner: the neon market
hero = {"name": "Rain", "hp": 35, "max_hp": 60, "power": 12, "gold": 75}
inventory = []
items = {
    "potion": {"price": 10, "heal": 20},
    "rain cloak": {"price": 25, "max_hp": 15},
    "steel sword": {"price": 40, "power": 6},
}


def show_shop():
    print("=" * 30)
    print("   THE NEON MARKET")
    print("=" * 30)
    for name, info in items.items():
        print(f"   {name:<12} {info['price']:>3} gold")
    print("=" * 30)


def buy(name):
    if name not in items:
        print("We don't sell that here.")
    elif hero["gold"] < items[name]["price"]:
        print("Not enough gold!")
    else:
        hero["gold"] -= items[name]["price"]
        inventory.append(name)
        print(f"You buy a {name}. Gold left: {hero['gold']}")


def use(name):
    """Every item's effect comes from the items dictionary."""
    effect = items[name]
    hero["max_hp"] += effect.get("max_hp", 0)
    hero["power"] += effect.get("power", 0)
    hero["hp"] = min(hero["max_hp"], hero["hp"] + effect.get("heal", 0))
    inventory.remove(name)
    print(f"You use the {name}.")


show_shop()
while True:
    choice = input("Buy what? (or 'done') ").strip().lower()
    if choice == "done":
        break
    buy(choice)

for name in inventory[:]:
    use(name)

print()
for key, value in hero.items():
    print(f"   {key:<7}: {value}")
