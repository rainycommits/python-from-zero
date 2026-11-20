# Try it yourself: an example answer for lesson 05
# A third door with a shop, and a hero who has the key.
hp = 30
gold = 10
has_key = True

print("Three doors glow in the rain.")
door = input("Left, middle or right? ").strip().lower()

if door == "left" and has_key:
    print("The key turns. You find 50 gold.")
    gold += 50
elif door == "middle":
    print("A tiny shop. A potion costs 10 gold.")
    if gold >= 10:
        gold -= 10
        hp += 40
        print("You drink it. You feel better.")
elif door == "right":
    print("A slime! You run back into the rain.")
else:
    print("You stand still and get very wet.")

print(f"HP: {hp}   Gold: {gold}")
