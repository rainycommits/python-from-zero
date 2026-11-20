# Rain Runner: a turn-based battle
hp = 40
max_hp = 40
power = 12
slime_hp = 45
slime_armor = 2
slime_power = 9
turn = 1
ran_away = False

print("A slime blocks the street!")
while hp > 0 and slime_hp > 0:
    action = input(f"Turn {turn} | HP {hp} | [a]ttack [h]eal [r]un? ")

    if action == "a":
        damage = max(0, power - slime_armor)
        slime_hp -= damage
        print(f"  You hit for {damage}. Slime HP: {max(0, slime_hp)}")
    elif action == "h":
        hp = min(max_hp, hp + 15)
        print(f"  You drink a potion. HP: {hp}")
    elif action == "r":
        ran_away = True
        break                   # leave the battle
    else:
        print("  You slip in a puddle!")

    if slime_hp <= 0:
        break
    hp -= slime_power
    print(f"  The slime hits for {slime_power}.")
    turn += 1

if ran_away:
    print("You run into the rain. The slime does not follow.")
elif hp > 0:
    print(f"Victory in {turn} turns! +30 XP")
else:
    print("*  G A M E   O V E R  *")
