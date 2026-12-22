# Assembly example: a table placed with plain positions (no joints)
# one leg solid, used four times -> the parts list counts 4 legs
top = part(translate([0, 0, 40], cube([80, 50, 4])), material="wood")
leg = cube([5, 5, 40])

leg1 = part(leg, material="wood", at=[2, 2, 0])
leg2 = part(leg, material="wood", at=[73, 2, 0])
leg3 = part(leg, material="wood", at=[2, 43, 0])
leg4 = part(leg, material="wood", at=[73, 43, 0])

asm = assembly(top, leg1, leg2, leg3, leg4)
show(asm)
show(interference(asm), "red")
bom(asm)
