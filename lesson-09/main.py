# Rain Runner: monster waves
waves = [["slime"], ["slime", "bat"], ["bat", "bat", "golem"],
         ["golem", "golem"]]
hp = 60
xp = 0
defeated = []

for number, wave in enumerate(waves, start=1):
    print(f"--- Wave {number}: {len(wave)} monsters ---")
    for monster in wave:
        if monster == "slime":
            hp -= 4
            xp += 10
        elif monster == "bat":
            hp -= 6
            xp += 15
        else:
            hp -= 15
            xp += 40
        defeated.append(monster)
        print(f"  You beat the {monster}. HP: {hp}  XP: {xp}")
    if hp <= 20:
        print("  You are too hurt to go on. You retreat.")
        break

print()
print(f"Monsters defeated: {len(defeated)}")
for name in ["slime", "bat", "golem"]:
    print(f"  {name:<6} x {defeated.count(name)}")
