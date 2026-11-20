# Try it yourself: an example answer for lesson 16
# An inn: resting costs 15 gold and raises an error when it makes no sense.


class Hero:
    def __init__(self, hp, max_hp, gold):
        self.hp = hp
        self.max_hp = max_hp
        self.gold = gold

    def rest(self, price):
        if self.hp == self.max_hp:
            raise ValueError("You are not tired.")
        if self.gold < price:
            raise ValueError(f"A room costs {price} gold.")
        self.gold -= price
        self.hp = self.max_hp


for hero in (Hero(40, 70, 30), Hero(70, 70, 30), Hero(40, 70, 5)):
    try:
        hero.rest(15)
    except ValueError as error:
        print(f"Innkeeper: {error}")
    else:
        print(f"You sleep well. HP {hero.hp}, gold {hero.gold}")
    finally:
        print("The innkeeper waves goodbye.")
