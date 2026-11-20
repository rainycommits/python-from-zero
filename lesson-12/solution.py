# Try it yourself: an example answer for lesson 12
# A new monster, a new item, and a boss that heals itself once.
import random

hero = {"hp": 90, "power": 18}
storm_wolf = {"name": "storm wolf", "hp": 40, "power": 11}
amulet = {"name": "rain amulet", "power": 3}
boss = {"name": "STORM GOLEM", "hp": 120, "power": 15}

hero["power"] += amulet["power"]
print(f"You wear the {amulet['name']}. Power: {hero['power']}")


def fight(monster, heals_once=False):
    enemy_hp = monster["hp"]
    healed = False
    while hero["hp"] > 0 and enemy_hp > 0:
        enemy_hp -= random.randint(hero["power"] - 3, hero["power"] + 3)
        if heals_once and not healed and 0 < enemy_hp < 40:
            enemy_hp += 30
            healed = True
            print(f"  The {monster['name']} heals itself! HP: {enemy_hp}")
        if enemy_hp > 0:
            hero["hp"] -= random.randint(monster["power"] - 3,
                                         monster["power"] + 3)
    result = "wins" if hero["hp"] > 0 else "falls"
    print(f"Against the {monster['name']}, the hero {result}.")


fight(storm_wolf)
fight(boss, heals_once=True)
