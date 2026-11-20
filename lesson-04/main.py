# Rain Runner: the damage formula
crit = 1.5       # a critical hit does 50% more

dagger, sword, axe = 9, 14, 20     # attack of each weapon
slime, golem = 2, 15               # armor of each enemy

print("=" * 40)
print("   WEAPON    vs SLIME      vs GOLEM")
print("=" * 40)

hit, big = max(0, dagger - slime), max(0, dagger - golem)
print(f"   Dagger    {hit} / {round(hit * crit)}", end="")
print(f"      {big} / {round(big * crit)}")

hit, big = max(0, sword - slime), max(0, sword - golem)
print(f"   Sword     {hit} / {round(hit * crit)}", end="")
print(f"     {big} / {round(big * crit)}")

hit, big = max(0, axe - slime), max(0, axe - golem)
print(f"   Axe       {hit} / {round(hit * crit)}", end="")
print(f"     {big} / {round(big * crit)}")

print("=" * 40)
print("   normal / critical damage")
