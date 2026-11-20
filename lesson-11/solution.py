# Try it yourself: an example answer for lesson 11
# A storm bow in the shop, and a sell() function.
hero = {"name": "Rain", "gold": 75}
inventory = ["rusty sword"]
items = {
    "potion": {"price": 10},
    "rusty sword": {"price": 8},
    "storm bow": {"price": 60, "power": 9},
}


def sell(name):
    if name in inventory:
        inventory.remove(name)
        hero["gold"] += items[name]["price"] // 2
        print(f"You sell the {name}. Gold: {hero['gold']}")


def buy(name):
    if hero["gold"] >= items[name]["price"]:
        hero["gold"] -= items[name]["price"]
        inventory.append(name)
        print(f"You buy the {name}. Gold: {hero['gold']}")


print("Before:", hero, inventory)
sell("rusty sword")
buy("storm bow")
print("After:", hero, inventory)
