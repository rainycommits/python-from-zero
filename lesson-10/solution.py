# Try it yourself: an example answer for lesson 10
# A loot() function and a battle() that takes the hero's power.
import random


def damage(power, armor):
    return max(0, power - armor)


def loot():
    """Pick a random reward."""
    return random.choice(["potion", "10 gold", "rain cloak", "old boot"])


def battle(name, monster_hp, hero_power):
    turns = 0
    while monster_hp > 0:
        monster_hp -= damage(hero_power, 2)
        turns += 1
    print(f"The {name} falls after {turns} hits.")


for monster in ["slime", "bat"]:
    battle(monster, 30, hero_power=14)
    print("  You found:", loot())
