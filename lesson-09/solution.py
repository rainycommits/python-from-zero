# Try it yourself: an example answer for lesson 09
# A potion after every wave, and a new monster: the storm wolf.
waves = [["slime"], ["slime", "bat"], ["bat", "golem"], ["storm wolf"]]
hp = 60
max_hp = 60

for number, wave in enumerate(waves, start=1):
    print(f"--- Wave {number} ---")
    for monster in wave:
        if monster == "slime":
            hp -= 4
        elif monster == "bat":
            hp -= 6
        elif monster == "storm wolf":
            hp -= 20
        else:
            hp -= 15
        print(f"  You beat the {monster}. HP: {hp}")
    hp = min(max_hp, hp + 10)
    print(f"  Potion! HP: {hp}")
