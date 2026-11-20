# Lesson 16: errors. The town survives anything the player types.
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

    def buy(self, price, count):
        """Pay for count items, or raise an error if gold is short."""
        if count < 1:
            raise ValueError("Buy at least one.")
        cost = price * count
        if cost > self.gold:
            raise ValueError(f"That costs {cost} gold. You have {self.gold}.")
        self.gold -= cost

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


PRICES = {"potion": 10, "sword": 45}


def ask_number(prompt, low, high):
    """Ask until the player types a whole number from low to high."""
    while True:
        answer = input(prompt)
        try:
            number = int(answer)
        except ValueError:
            print(f"  '{answer}' is not a number.")
            continue
        if low <= number <= high:
            return number
        print(f"  Pick a number from {low} to {high}.")


def shop(hero):
    print(f"  Gold: {hero.gold}.  potion 10  |  sword 45")
    name = input("  Buy what? ").strip().lower()
    try:
        price = PRICES[name]
        count = ask_number("  How many? ", 0, 9)
        hero.buy(price, count)
    except KeyError:
        print(f"  The shop has no '{name}'.")
    except ValueError as error:
        print(f"  {error}")
    else:
        if name == "potion":
            hero.potions += count
        else:
            hero.power += 6 * count
        print(f"  You buy {count} x {name}. Gold left: {hero.gold}")


def main():
    random.seed(16)    # the same story every run
    rain = Hero("Rain", 70, 14)
    monsters = [("slime", 30, 7, 25, 8), ("bat", 22, 9, 30, 10),
                ("golem", 55, 12, 60, 25)]
    while rain.is_alive():
        print(f"TOWN | {rain} | level {rain.level} | gold {rain.gold}")
        choice = ask_number("1 fight  2 shop  3 boss  4 quit > ", 1, 4)
        if choice == 1:
            battle(rain, Monster(*random.choice(monsters)))
        elif choice == 2:
            shop(rain)
        elif choice == 3 and rain.level < 3:
            print("  The Storm Golem laughs. Reach level 3 first.")
        elif choice == 3:
            if battle(rain, Boss("STORM GOLEM", 120, 15, armor=3)):
                print("The storm breaks. YOU WIN!")
                return
        else:
            print("See you next time.")
            return
    print("*  G A M E   O V E R  *")


try:
    main()
except (EOFError, KeyboardInterrupt):
    print("\nThe input stopped. Goodbye!")
