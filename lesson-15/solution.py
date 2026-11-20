# Try it yourself: an example answer for lesson 15
# A Mage is a Hero with mana and a spell that ignores armor.
import random


class Character:
    def __init__(self, name, hp, power):
        self.name = name
        self.hp = hp
        self.power = power

    def take_hit(self, damage):
        self.hp = max(0, self.hp - damage)
        return damage


class Boss(Character):
    def __init__(self, name, hp, power, armor):
        super().__init__(name, hp, power)
        self.armor = armor

    def take_hit(self, damage):
        return super().take_hit(max(1, damage - self.armor))


class Hero(Character):
    def attack(self, target):
        damage = target.take_hit(random.randint(self.power - 3, self.power + 3))
        print(f"  {self.name} hits {target.name} for {damage}.")


class Mage(Hero):
    def __init__(self, name, hp, power, mana):
        super().__init__(name, hp, power)
        self.mana = mana

    def attack(self, target):
        if self.mana < 10:
            super().attack(target)    # out of mana: a normal hit
            return
        self.mana -= 10
        target.hp = max(0, target.hp - self.power * 2)   # skips the armor
        print(f"  {self.name} casts a rain bolt for {self.power * 2}!")


random.seed(15)
boss = Boss("STORM GOLEM", 120, 15, armor=3)
for hero in (Hero("Rain", 70, 14), Mage("Mist", 50, 12, mana=30)):
    for turn in range(4):
        hero.attack(boss)
print(f"The boss has {boss.hp} HP left.")
