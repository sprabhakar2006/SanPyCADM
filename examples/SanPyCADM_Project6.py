
pl1=swp_surf(plane_from_equation([0,0,1,135]))
pl2=swp_surf(plane_from_equation([1,0,0,135]))
pl3=swp_surf(plane_from_equation([-1,0,0,135]))
s1=swp(extrude_on_plane(sec1,sec1_plane,-10))
s2=swp(extrude_on_plane(sec3,sec3_plane,-10))
s3=swp(extrude_on_plane(sec5,sec5_plane,-10))
s4=translate(a_(sec2_normal)*.5,[swp(extrude_on_plane(sec2[i],sec2_plane,-11)) for i in range(8)])
s5=translate(a_(sec4_normal)*.5,[swp(extrude_on_plane(sec4[i],sec4_plane,-11)) for i in range(8)])
s6=translate(a_(sec6_normal)*.5,[swp(extrude_on_plane(sec6[i],sec6_plane,-11)) for i in range(8)])

s1=difference(s1,*s4)
s2=difference(s2,*s5)
s3=difference(s3,*s6)
s4= swp(translate(a_(c1_normal)*-0.5,extrude_on_plane(c1,c1_plane,-100)))
s5=swp(translate(a_(c2_normal)*-0.5,extrude_on_plane(c2,c2_plane,-100)))
s6=swp(translate(a_(c3_normal)*-0.5,extrude_on_plane(c3,c3_plane,-100)))
s7=sphere(90)
s8=union([s1,s2,s3,s4,s5,s6,s7])
s9=swp(translate(a_(c4_normal)*0.5,extrude_on_plane(c4,c4_plane,-100)))
s10=swp(translate(a_(c5_normal)*0.5,extrude_on_plane(c5,c5_plane,-100)))
s11=swp(translate(a_(c6_normal)*0.5,extrude_on_plane(c6,c6_plane,-100)))
s12=sphere(80)
s13=union([s9,s10,s11,s12])
s14=difference(s8,s13)
# show(*[p for p in [pl1,pl2,pl3]],s14)
e1 = [s14.edges()[i] for i in [68, 67, 73, 72, 55, 54, 71, 70]]  # <- probe list tool: e1
s14 = fillet(s14, e1, 5)  # <- probe fillet tool: e1
e2 = [s14.edges()[i] for i in [87, 89, 2, 5, 91, 93]]  # <- probe list tool: e2
s14 = fillet(s14, e2, 5)  # <- probe fillet tool: e2
e3 = [s14.edges()[i] for i in [165, 163, 41, 43, 201, 199]]  # <- probe list tool: e3
s14 = chamfer(s14, e3, 2)  # <- probe fillet tool: e3
e4 = [s14.edges()[i] for i in [93, 91, 32, 33, 89, 87]]  # <- probe list tool: e4
s14 = chamfer(s14, e4, 5)  # <- probe fillet tool: e4
show(s14)