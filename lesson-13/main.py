# Lesson 13: classes. The hero becomes an object with its own actions.


class Hero:
    """A hero: data (attributes) and actions (methods) in one place."""

    def __init__(self, name, hp, power):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.power = power
        self.gold = 30

    def is_alive(self):
        return self.hp > 0

    def take_hit(self, damage):
        self.hp = max(0, self.hp - damage)
        print(f"{self.name} takes {damage} damage. HP: {self.hp}")

    def heal(self, amount):
        self.hp = min(self.max_hp, self.hp + amount)
        print(f"{self.name} heals. HP: {self.hp}")

    def show_card(self):
        print("-" * 30)
        print(f"   name  : {self.name}")
        print(f"   hp    : {self.hp}/{self.max_hp}")
        print(f"   power : {self.power}")
        print(f"   gold  : {self.gold}")
        print("-" * 30)


rain = Hero("Rain", 60, 12)
storm = Hero("Storm", 45, 16)

rain.show_card()
storm.show_card()

rain.take_hit(20)
rain.heal(50)
storm.take_hit(50)

for hero in (rain, storm):
    status = "standing" if hero.is_alive() else "down"
    print(f"{hero.name} is {status}.")
