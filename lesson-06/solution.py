# Try it yourself: an example answer for lesson 06
# The same battle, but the hero only has 3 potions.
hp = 40
max_hp = 40
power = 12
potions = 3
slime_hp = 45
slime_armor = 2
slime_power = 9
turn = 1

while hp > 0 and slime_hp > 0:
    action = input(f"Turn {turn} | HP {hp} | potions {potions} | [a]/[h]? ")

    if action == "a":
        damage = max(0, power - slime_armor)
        slime_hp -= damage
        print(f"  You hit for {damage}. Slime HP: {max(0, slime_hp)}")
    elif action == "h" and potions > 0:
        potions -= 1
        hp = min(max_hp, hp + 15)
        print(f"  You drink a potion. HP: {hp}")
    elif action == "h":
        print("  No potions left!")

    if slime_hp <= 0:
        break
    hp -= slime_power
    turn += 1

print("Victory!" if hp > 0 else "*  G A M E   O V E R  *")
