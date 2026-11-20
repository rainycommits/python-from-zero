# Try it yourself: an example answer for lesson 13
# Mana for the hero, and a spell that costs mana.


class Hero:
    def __init__(self, name, hp, power, mana):
        self.name = name
        self.hp = hp
        self.power = power
        self.mana = mana

    def cast(self, spell, cost):
        if self.mana < cost:
            print(f"{self.name} is out of mana for {spell}.")
            return
        self.mana -= cost
        print(f"{self.name} casts {spell}! Mana left: {self.mana}")


rain = Hero("Rain", 60, 12, mana=25)
rain.cast("rain bolt", 10)
rain.cast("rain bolt", 10)
rain.cast("thunder", 10)
