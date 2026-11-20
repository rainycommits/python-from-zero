# Try it yourself: an example answer for lesson 04
# A fire spell that ignores armor, and a golem that resists fire.
crit = 1.5
fire = 10
slime_armor, golem_armor = 2, 15

print("=" * 40)
print("   SPELL     vs SLIME      vs GOLEM")
print("=" * 40)

on_slime = fire              # fire ignores armor
on_golem = fire // 2         # the golem resists: half damage
print(f"   Fire      {on_slime} / {round(on_slime * crit)}", end="")
print(f"     {on_golem} / {round(on_golem * crit)}")
print("=" * 40)
