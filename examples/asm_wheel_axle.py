# Assembly example: a wheel that turns and slides on an axle (cylindrical joint)
axle = part(cylinder(r=5, h=60), material="steel")
wheel = part(difference(cylinder(r=25, h=10), cylinder(r=5, h=10),
                        translate([15, 0, 0], cylinder(r=4, h=10))), material="nylon")

a = param("wheel angle", 30, 0, 360)
h = param("wheel height", 0, -25, 25)

# the wheel's bore (a cylinder face) on the axle's outside face:
# same axis, centred on the axle's middle, then turned by a and moved by h
joint("cylindrical", wheel.faces()[3], axle.faces()[0], angle=a, distance=h)

asm = assembly(axle, wheel)
show(asm)
interference(asm)
bom(asm)
