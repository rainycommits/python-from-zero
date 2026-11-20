# Try it yourself: an example answer for lesson 14
# The hero drinks a potion when HP drops below 20, so the golem can be beaten.
import random


class Character:
    def __init__(self, name, hp, power):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.power = power

    def is_alive(self):
        return self.hp > 0

    def attack(self, target):
        damage = random.randint(self.power - 3, self.power + 3)
        target.hp = max(0, target.hp - damage)
        print(f"  {self.name} hits {target.name} for {damage}.")


class Hero(Character):
    def __init__(self, name, hp, power, potions):
        super().__init__(name, hp, power)
        self.potions = potions

    def drink_potion(self):
        self.potions -= 1
        self.hp = min(self.max_hp, self.hp + 25)
        print(f"  Glug. HP {self.hp}, potions left: {self.potions}")


random.seed(14)
rain = Hero("Rain", 60, 12, potions=2)
for monster in [Character("slime", 30, 7), Character("bat", 22, 9),
                Character("golem", 55, 12)]:
    while rain.is_alive() and monster.is_alive():
        if rain.hp < 20 and rain.potions > 0:
            rain.drink_potion()
        else:
            rain.attack(monster)
        if monster.is_alive():
            monster.attack(rain)
    print(f"{monster.name}: {'beaten' if rain.is_alive() else 'too strong'}")
