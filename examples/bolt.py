# M6-size bolt used by asm_bolted_plate.py: head on top, shank pointing down
head = cylinder(r=5, h=4)
shank = translate([0, 0, -16], cylinder(r=2.9, h=16))
bolt = union(head, shank)
show(bolt)
