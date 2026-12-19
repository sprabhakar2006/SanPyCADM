s1=sec1
p1=rot('x90',path1)
s2=sec2
p2=rot('x90',path2)
s3=sweep_sec2path(s1,p1)
s4=sweep_sec2path(s2,p2)
s5=swp([flip(s3[i])+s4[i] for i in range(len(s3))])
s6=cylinder(r=55/2,h=20)
s7=translate([-50,0,50],rot('y90',s6))
p3=rot('x90',path3)
p4=rot('x90',path4)
s8=flip(sweep_sec2path(sec3,p3))
s9=flip(sweep_sec2path(sec4,p4))
s10=swp([flip(s8[i])+s9[i] for i in range(len(s8))])
s11=swp(extrude_on_plane(sec5,sec5_plane,-20))
s12=union([s5,s6,s7,s10,s11])
e1 = [s12.edges()[i] for i in [235, 234, 90, 89]]  # <- probe list tool: e1
s12 = fillet(s12, e1, 2)  # <- probe fillet tool: e1
e2 = [s12.edges()[i] for i in [23, 26]]  # <- probe list tool: e2
s12 = fillet(s12, e2, 2)  # <- probe fillet tool: e2
e3 = [s12.edges()[i] for i in [66, 67, 58, 37, 31, 25, 42, 56, 62, 23, 139, 173, 176, 167, 143, 135, 141, 171]]  # <- probe list tool: e3
s12 = fillet(s12, e3, 2)  # <- probe fillet tool: e3
e4 = [s12.edges()[i] for i in [166, 221, 27, 66, 168, 218, 24, 76]]  # <- probe list tool: e4
s12 = fillet_ball(s12, e4, 2)  # <- probe fillet tool: e4
e5 = [s12.edges()[i] for i in [601, 600, 603, 615, 621, 617, 596, 606, 611, 616, 625, 631, 629, 626, 653, 654, 659, 657]]  # <- probe list tool: e5
s12 = fillet_variable(s12, e5, 1.5)  # <- probe fillet tool: e5

e6 = [s12.edges()[i] for i in [280, 276]]  # <- probe list tool: e6
s12 = fillet(s12, e6, 0.8)  # <- probe fillet tool: e6
e7 = [s12.edges()[i] for i in [267, 304]]  # <- probe list tool: e7
s12 = fillet(s12, e7, 0.8)  # <- probe fillet tool: e7
e8 = [s12.edges()[i] for i in [70, 82]]  # <- probe list tool: e8
s12 = fillet(s12, e8, 0.8)  # <- probe fillet tool: e8
e9 = [s12.edges()[i] for i in [175, 215]]  # <- probe list tool: e9
s12 = fillet_variable(s12, e9, 0.8)  # <- probe fillet tool: e9
s13=translate([0,0,0.5],swp(extrude_on_plane(c1,c1_plane,-22)))
s14=translate([-0.5,0,50],swp(extrude_on_plane(c2,c2_plane,-22)))
s15=translate([0,0,0.5],swp(extrude_on_plane(c3,c3_plane,-22)))
pl1=swp_surf(plane_from_equation([0,-1,0,0]))
s16=surface_line_vector(sq1_3d,[0,-1,0],1)
s17=difference(s12,s13,s14,s15,s16)
show(s17)


