# Try it yourself: an example answer for lesson 08
# The inventory with a drop command.
inventory = ["potion", "steel sword", "rain cloak"]

while True:
    command = input("[s]how [d]rop [q]uit? ")

    if command == "s":
        print("  ", inventory)
    elif command == "d":
        item = input("   Drop what? ").strip().lower()
        if item in inventory:
            inventory.remove(item)
            print(f"   You drop the {item}.")
        else:
            print("   You don't have that.")
    elif command == "q":
        break
