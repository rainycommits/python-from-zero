# Rain Runner: functions
import random


def show_title(chapter):
    print("=" * 32)
    print("        R A I N   R U N N E R")
    print("   ", chapter)
    print("=" * 32)


def damage(power, armor, crit=1.0):
    """How much damage a hit does. The same formula as lesson 4."""
    return round(max(0, power - armor) * crit)


def roll_hit(power, armor):
    """A random hit with a 25% chance to be critical."""
    crit = 1.5 if random.random() < 0.25 else 1.0
    return damage(random.randint(power - 3, power + 3), armor, crit)


def heal(hp, max_hp, amount=15):
    return min(max_hp, hp + amount)


def battle(name, monster_hp, monster_power, hp):
    """Fight one monster. Gives back the hero's HP after the fight."""
    print(f"A {name} appears!")
    while hp > 0 and monster_hp > 0:
        monster_hp -= roll_hit(12, 2)
        if monster_hp > 0:
            hp -= roll_hit(monster_power, 1)
    print(f"  The {name} is gone. HP left: {max(0, hp)}")
    return hp


def main():
    show_title("Chapter 1: the flooded street")
    hp, max_hp = 60, 60
    monsters = [("slime", 30, 6), ("bat", 20, 8), ("golem", 50, 10)]
    for name, monster_hp, power in monsters:
        hp = battle(name, monster_hp, power, hp)
        if hp <= 0:
            print("*  G A M E   O V E R  *")
            return
        hp = heal(hp, max_hp)
        print(f"  You drink a potion. HP: {hp}")
    print("The street is safe. Chapter 1 complete!")


main()
