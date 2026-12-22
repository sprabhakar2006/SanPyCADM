# Assembly example: a plate with two bolts from another script (bolt.py)
# the same file twice gives two separate bolts; the parts list counts 2
plate = part(difference(cube([60, 30, 5]),
                        translate([15, 15, 0], cylinder(r=3, h=5)),
                        translate([45, 15, 0], cylinder(r=3, h=5))), material="aluminium")
bolt1 = part("bolt.py", material="steel")
bolt2 = part("bolt.py", material="steel")

# the circle where shank meets head, onto the circle at the top of each hole
joint("fixed", bolt1.edges()[3], plate.edges()[9])
joint("fixed", bolt2.edges()[3], plate.edges()[10])

asm = assembly(plate, bolt1, bolt2)
show(asm)
show(interference(asm), "red")
bom(asm)
