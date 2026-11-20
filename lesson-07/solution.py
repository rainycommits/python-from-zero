# Try it yourself: an example answer for lesson 07
# A mythic drop and a slime that can land critical hits too.
import random

hp = 40
power = 12
slime_hp = 45
turn = 1

while hp > 0 and slime_hp > 0:
    damage = random.randint(power - 3, power + 3)
    if random.random() < 0.25:
        damage = round(damage * 1.5)
    slime_hp -= damage
    if slime_hp <= 0:
        break
    slime_damage = random.randint(4, 10)
    if random.random() < 0.10:               # the slime's own crit
        slime_damage *= 2
        print(f"Turn {turn}: the slime lands a CRITICAL hit!")
    hp -= slime_damage
    turn += 1

print(f"The battle took {turn} turns.")
if hp > 0:
    roll = random.randint(1, 100)
    if roll == 1:
        print("MYTHIC: the Storm Crown!")
    elif roll <= 6:
        print("LEGENDARY: the Rain Blade!")
    else:
        print("Common loot.")
else:
    print("*  G A M E   O V E R  *")
