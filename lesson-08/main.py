# Rain Runner: the inventory
inventory = ["potion", "steel sword", "rain cloak"]
max_slots = 5
hp = 20

while True:
    command = input("[s]how [u]se potion [p]ick up [q]uit? ")

    if command == "s":
        i = 0
        while i < len(inventory):
            print(f"   {i + 1}. {inventory[i]}")
            i += 1
    elif command == "u" and "potion" in inventory:
        inventory.remove("potion")
        hp += 15
        print(f"   Glug. HP: {hp}")
    elif command == "u":
        print("   No potions left!")
    elif command == "p" and len(inventory) < max_slots:
        inventory.append("gold ring")
        print("   You pick up a gold ring.")
    elif command == "p":
        print("   Your bag is full.")
    elif command == "q":
        break

print(f"You leave with {len(inventory)} items and {hp} HP.")
