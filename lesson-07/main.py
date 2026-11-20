# Rain Runner: luck
import random

hp = 40
power = 12
crit_chance = 0.25
slime_hp = 45
turn = 1

print("A slime blocks the street!")
while hp > 0 and slime_hp > 0:
    damage = random.randint(power - 3, power + 3)
    if random.random() < crit_chance:
        damage = round(damage * 1.5)
        print(f"Turn {turn}: CRITICAL! You hit for {damage}")
    else:
        print(f"Turn {turn}: You hit for {damage}")
    slime_hp -= damage
    if slime_hp <= 0:
        break

    slime_damage = random.randint(4, 10)
    hp -= slime_damage
    print(f"        The slime hits back for {slime_damage}. HP: {hp}")
    turn += 1

if hp > 0:
    print("Victory!")
    roll = random.randint(1, 100)          # the loot table
    if roll <= 5:
        print(f"[{roll}] LEGENDARY: the Rain Blade!")
    elif roll <= 30:
        print(f"[{roll}] Rare: a glowing potion")
    else:
        print(f"[{roll}] Common: {random.randint(5, 20)} gold")
else:
    print("*  G A M E   O V E R  *")
