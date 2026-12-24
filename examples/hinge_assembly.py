# Hinge assembly: three parts, two joints
# base and leaf are the scripts hinge_base.py / hinge_leaf.py in this folder,
# the pin is made here. Drag the "hinge angle" slider to open the hinge.
base = part("hinge_base.py", material="steel")
leaf = part("hinge_leaf.py", material="aluminium")
pin = part(rotate([-90, 0, 0], cylinder(r=2, h=40)), material="brass")

a = param("hinge angle", 90, 0, 180)

joint("fixed", pin.edges()[2], base.edges()[4])                  # pin end circle on the hole end circle
joint("revolute", leaf.faces()[23], pin.faces()[0], angle=a)      # leaf hole turns about the pin

asm = assembly(base, leaf, pin)
show(asm)
# show(interference(asm), "red")
bom(asm)
# export_step(asm, "hinge.step")   # one STEP file, a named solid per part (save this script first: it is written next to it)
