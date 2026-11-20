# Lesson 14: objects working together. A hero object fights monster objects.
import random


class Hero:
    def __init__(self, name, hp, power):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.power = power
        self.xp = 0
        self.gold = 30

    def __str__(self):
        return f"{self.name} (HP {self.hp}/{self.max_hp})"

    def is_alive(self):
        return self.hp > 0

    def take_hit(self, damage):
        self.hp = max(0, self.hp - damage)

    def attack(self, monster):
        damage = random.randint(self.power - 3, self.power + 3)
        monster.take_hit(damage)
        print(f"  {self.name} hits the {monster.name} for {damage}.")


class Monster:
    def __init__(self, name, hp, power, xp, gold):
        self.name = name
        self.hp = hp
        self.power = power
        self.xp = xp
        self.gold = gold

    def __str__(self):
        return f"{self.name} (HP {self.hp})"

    def is_alive(self):
        return self.hp > 0

    def take_hit(self, damage):
        self.hp = max(0, self.hp - damage)

    def attack(self, hero):
        damage = random.randint(self.power - 2, self.power + 2)
        hero.take_hit(damage)
        print(f"  The {self.name} hits {hero.name} for {damage}.")


def battle(hero, monster):
    """Fight until one side falls. True means the hero won."""
    print(f"A {monster} appears!")
    while hero.is_alive() and monster.is_alive():
        hero.attack(monster)
        if monster.is_alive():
            monster.attack(hero)
    if not hero.is_alive():
        print("  The hero falls...")
        return False
    hero.xp += monster.xp
    hero.gold += monster.gold
    print(f"  Victory! {hero}  +{monster.xp} XP, +{monster.gold} gold")
    return True


random.seed(14)    # the same fights every run
rain = Hero("Rain", 60, 12)
monsters = [
    Monster("slime", 30, 7, 25, 8),
    Monster("bat", 22, 9, 30, 10),
    Monster("golem", 55, 12, 60, 25),
]
for monster in monsters:
    if not battle(rain, monster):
        break
print(f"End of the night: {rain}, XP {rain.xp}, gold {rain.gold}")
