# Rain Runner: Part 1 final, a complete text RPG
import random

hero = {"name": "Rain", "hp": 60, "max_hp": 60, "power": 12,
        "gold": 30, "xp": 0, "level": 1}
inventory = ["potion"]
items = {
    "potion": {"price": 10, "heal": 25},
    "rain cloak": {"price": 30, "max_hp": 20},
    "steel sword": {"price": 45, "power": 6},
}
monsters = [
    {"name": "slime", "hp": 30, "power": 7, "xp": 25, "gold": 8},
    {"name": "bat", "hp": 22, "power": 9, "xp": 30, "gold": 10},
    {"name": "golem", "hp": 55, "power": 12, "xp": 60, "gold": 25},
]
boss = {"name": "STORM GOLEM", "hp": 120, "power": 15, "xp": 0, "gold": 0}


def title():
    print("=" * 34)
    print("       R A I N   R U N N E R")
    print("=" * 34)


def show_card():
    print("-" * 34)
    for key in ("name", "level", "hp", "power", "gold", "xp"):
        print(f"   {key:<6}: {hero[key]}")
    print(f"   bag   : {', '.join(inventory) or 'empty'}")
    print("-" * 34)


def roll_hit(power, armor=1):
    crit = 1.5 if random.random() < 0.2 else 1.0
    return round(max(0, random.randint(power - 3, power + 3) - armor) * crit)


def use_potion():
    if "potion" not in inventory:
        print("  No potions left!")
        return
    inventory.remove("potion")
    hero["hp"] = min(hero["max_hp"], hero["hp"] + items["potion"]["heal"])
    print(f"  Glug. HP: {hero['hp']}")


def battle(monster):
    """Fight one monster. True means the hero won."""
    enemy_hp = monster["hp"]
    print(f"A {monster['name']} appears! (HP {enemy_hp})")
    while hero["hp"] > 0 and enemy_hp > 0:
        choice = input(f"  HP {hero['hp']} | [a]ttack [h]eal [r]un? ")
        if choice == "r":
            print("  You run back to town.")
            return False
        if choice == "h":
            use_potion()
        else:
            damage = roll_hit(hero["power"])
            enemy_hp -= damage
            print(f"  You hit for {damage}. Enemy HP: {max(0, enemy_hp)}")
        if enemy_hp > 0:
            hero["hp"] -= roll_hit(monster["power"])
    if hero["hp"] <= 0:
        return False
    hero["xp"] += monster["xp"]
    hero["gold"] += monster["gold"]
    print(f"  Victory! +{monster['xp']} XP, +{monster['gold']} gold")
    return True


def level_up():
    while hero["xp"] >= hero["level"] * 50:
        hero["xp"] -= hero["level"] * 50
        hero["level"] += 1
        hero["max_hp"] += 10
        hero["power"] += 2
        hero["hp"] = hero["max_hp"]
        print(f"  LEVEL UP! You are level {hero['level']}.")


def shop():
    for name, info in items.items():
        print(f"   {name:<12} {info['price']:>3} gold")
    name = input("  Buy what? ").strip().lower()
    if name in items and hero["gold"] >= items[name]["price"]:
        hero["gold"] -= items[name]["price"]
        hero["max_hp"] += items[name].get("max_hp", 0)
        hero["power"] += items[name].get("power", 0)
        if name == "potion":
            inventory.append(name)
        print(f"  You buy the {name}.")
    else:
        print("  Nothing bought.")


def main():
    title()
    while hero["hp"] > 0:
        choice = input("TOWN | [f]ight [s]hop [c]ard [b]oss [q]uit? ")
        if choice == "f":
            battle(random.choice(monsters))
            level_up()
        elif choice == "s":
            shop()
        elif choice == "c":
            show_card()
        elif choice == "b" and hero["level"] >= 3:
            if battle(boss):
                print("The storm breaks. The city is safe. YOU WIN!")
                return
        elif choice == "b":
            print("  The Storm Golem laughs. Reach level 3 first.")
        elif choice == "q":
            return
    print("*  G A M E   O V E R  *")


random.seed(4)    # the same story every run, so the video is repeatable
main()
