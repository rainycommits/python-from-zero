# Lesson 15: inheritance. Hero, Monster and Boss share one parent class.
import random


class Character:
    """Everything that can fight: heroes, monsters and bosses."""

    def __init__(self, name, hp, power):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.power = power

    def __str__(self):
        return f"{self.name} (HP {self.hp}/{self.max_hp})"

    def is_alive(self):
        return self.hp > 0

    def take_hit(self, damage):
        self.hp = max(0, self.hp - damage)
        return damage

    def attack(self, target):
        damage = random.randint(self.power - 3, self.power + 3)
        damage = target.take_hit(damage)
        print(f"  {self.name} hits {target.name} for {damage}.")


class Hero(Character):
    def __init__(self, name, hp, power):
        super().__init__(name, hp, power)
        self.level = 1
        self.xp = 0
        self.gold = 30
        self.potions = 2

    def drink_potion(self):
        self.potions -= 1
        self.hp = min(self.max_hp, self.hp + 25)
        print(f"  Glug. HP {self.hp}, potions left: {self.potions}")

    def gain(self, xp, gold):
        self.xp += xp
        self.gold += gold
        while self.xp >= self.level * 50:
            self.xp -= self.level * 50
            self.level += 1
            self.max_hp += 10
            self.power += 2
            self.hp = self.max_hp
            print(f"  LEVEL UP! {self.name} is level {self.level}.")


class Monster(Character):
    def __init__(self, name, hp, power, xp, gold):
        super().__init__(name, hp, power)
        self.xp = xp
        self.gold = gold


class Boss(Monster):
    """A monster with armor, and a rage when its HP gets low."""

    def __init__(self, name, hp, power, armor):
        super().__init__(name, hp, power, xp=100, gold=50)
        self.armor = armor
        self.enraged = False

    def take_hit(self, damage):
        return super().take_hit(max(1, damage - self.armor))

    def attack(self, target):
        if not self.enraged and self.hp < self.max_hp // 3:
            self.enraged = True
            self.power += 5
            print(f"  The {self.name} is ENRAGED! Power {self.power}")
        super().attack(target)


def battle(hero, monster):
    """Fight until one side falls. True means the hero won."""
    print(f"{monster} appears!")
    while hero.is_alive() and monster.is_alive():
        if hero.hp < 20 and hero.potions > 0:
            hero.drink_potion()
        else:
            hero.attack(monster)
        if monster.is_alive():
            monster.attack(hero)
    if not hero.is_alive():
        print("  The hero falls...")
        return False
    print(f"  Victory! {hero}")
    hero.gain(monster.xp, monster.gold)
    return True


random.seed(49)    # the same fights every run
rain = Hero("Rain", 70, 14)
enemies = [
    Monster("slime", 30, 7, 25, 8),
    Monster("bat", 22, 9, 30, 10),
    Monster("golem", 55, 12, 60, 25),
    Boss("STORM GOLEM", 120, 15, armor=3),
]
for enemy in enemies:
    if not battle(rain, enemy):
        break
print(f"{rain}, level {rain.level}, gold {rain.gold}")
print("Is the boss a Monster?", isinstance(enemies[-1], Monster))
