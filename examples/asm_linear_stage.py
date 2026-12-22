# Assembly example: a carriage sliding on a rail (slider joint)
# drag "travel" past 35 and the carriage hits the end stop
rail = part(cube([120, 20, 10]), material="steel")
stop = part(cube([10, 20, 10]), material="steel", at=[110, 0, 10])   # placed, no joint
carriage = part(cube([30, 30, 12]), material="aluminium")

t = param("travel", 0, -45, 45)

# carriage bottom face on the rail top face, sliding along x
joint("slider", carriage.faces()[4], rail.faces()[5], distance=t, axis=[1, 0, 0])

asm = assembly(rail, stop, carriage)
show(asm)
show(interference(asm), "red")
bom(asm)
