# Rain Runner: two doors
hp = 30
gold = 10
power = 8
has_key = False

print("Two doors glow in the rain.")
door = input("Left or right? ").strip().lower()

if door == "left" and not has_key:
    print("The chest is locked. You need a key.")
elif door == "left":
    print("A chest! You find 50 gold.")
    gold += 50
elif door == "right" and power > 12:
    print("A slime jumps out, but you are stronger!")
    gold += 20
elif door == "right" or door == "r":
    print("A slime jumps out and hits you!")
    hp -= 35
else:
    print("You stand still and get very wet.")

hp = max(0, hp)
if hp == 0:
    print()
    print("=" * 32)
    print("\t*  G A M E   O V E R  *")
    print(f"\tGold: {gold}")
    print("=" * 32)
else:
    print(f"HP: {hp}   Gold: {gold}")
    print("The rain goes on. So do you.")
