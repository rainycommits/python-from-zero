# Try it yourself: an example answer for lesson 03
# A pet, a border as wide as the name, and a favourite colour.
name = input("What is your name? ").strip().title()
pet = input("Name your pet: ").strip().title()
colour = input("Favourite colour: ").strip().lower()

print("=" * len(name))
print(name)
print("=" * len(name))
print(f"Pet   : {pet}")
print(f"{name} walks into the rain wearing a {colour} coat.")
