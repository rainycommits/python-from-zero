# Rain Runner: create your hero
print("=" * 32)
print("   CREATE YOUR HERO")
print("=" * 32)

name = input("What is your name? ")
name = name.strip().title()   # clean spaces, capital first letter
hero_class = input("Choose a class (Warrior, Mage, Runner): ")
hero_class = hero_class.strip().title()
level = 1
hp = 100
power = 12
gold = 75

print()
print(f"{name.upper()} THE {hero_class.upper()} ENTERS THE RAINY CITY")
print()
print("=" * 32)
print("   CHARACTER CARD")
print("=" * 32)
print(f"   Name  : {name}")
print(f"   Class : {hero_class}")
print(f"   Level : {level}")
print(f"   HP    : {hp} / {hp}")
print(f"   Power : {power}")
print(f"   Gold  : {gold}")
print("=" * 32)
print(f'   "{name}, the rain is waiting."')
