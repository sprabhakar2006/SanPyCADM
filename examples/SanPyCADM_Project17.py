
l1=translate([0,-20,10],rot('x90',cr2dt([[-20,0],[15,0],[40,30,2],[20,0]],10)))
l2=translate([0,85,-30],l1)
l3=cr3dt([[-20,-20,10],[0,25,0,2],[0,40,-30,2],[0,20,0]],10)
l4=translate([75,0,30],l3)
surf1=swp_surf(surface_from_4_lines(l1,l2,l3,l4))
s1=swp(linear_extrude(sec1,5))
s2=swp(linear_extrude(sec2,50))
s2=split(s2,surf1,'top')
s3=union([s1,s2])
e1 = [s3.edges()[i] for i in [14, 21, 24, 5, 3, 1, 17, 16, 6, 10, 13]]  # <- probe list tool: e1
s3 = fillet(s3, e1, 1)  # <- probe fillet tool: e1
e2 = [s3.edges()[i] for i in [55, 53]]  # <- probe list tool: e2
s3 = fillet(s3, e2, 1)  # <- probe fillet tool: e2
e3 = [s3.edges()[i] for i in [25, 19]]  # <- probe list tool: e3
s3 = fillet(s3, e3, 1)  # <- probe fillet tool: e3
s4=swp(linear_extrude(sec3,5))
s5=translate([0,0,1],swp(linear_extrude(sec4,5)))
s6=difference(s3,s4,s5)
show(s6)
