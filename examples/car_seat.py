s1=swp(linear_extrude(sec1,400))
f1 = s1.faces()[0]  # <- probe list tool: f1
f2 = s1.faces()[1]
f3 = s1.faces()[2]  # <- probe list tool: f3
x1=extend_arc3d (flip(l1_3d),15)
x2=flip(l2_3d)
x3=extend_arc3d( l3_3d,15)
s2=translate([-0.01,-0.01,0],swp_surf(SurfaceFrom3LinesInDifferentPlanes(x3,x1,x2)))
s3=split(s1,s2,'top')
s4=mirror_surface(s3,[0,0,1],[0,0,0])
s5=union([s3,s4])
x1=flip(sample_curve( s5.edges()[5],20))
x2=equidistant_path(c23(l4),19)
x3=flip(sample_curve(s5.edges()[32],20))
s6=convert_3lines2surface(x1,x2,x3,20)
e1 = [s5.edges()[i] for i in [11, 33]]  # <- probe list tool: e1
s5 = fillet(s5, e1, 110)  # <- probe fillet tool: e1
x4 = flip(sample_curve(wire_from_edges([s5.edges()[i] for i in [1, 0, 2]]) ,len(s6[0])))
x5=s6[0]
x6 =sample_curve( s5.edges()[3],20)
x7 =flip(sample_curve( s5.edges()[4],20))
s7=surface_from_4_lines(x4,x5,x6,x7)[12:]
s8=translate([0,0,0],swp(surface_line_vector(sec2_3d,a_(sec2_normal)*300,1)))
s5=difference(s5,s8)
x8=s6[-1]
x9 = sample_curve(s5.edges()[31],50)
x10 =flip(sample_curve(s5.edges()[15],50))
x11 = sample_curve(s5.edges()[21],50)
s9=surface_from_4_lines(x8,x9,x10,x11)
f4 =shell_from_faces([s5.faces()[i] for i in [0,4, 2, 1, 3, 5, 10]])
sh1=shell_from_faces([swp_surf(s6),swp_surf(s7),swp_surf(s9)]+list(f4.faces()),tol=1)
sh1=merge_faces(sh1,[sh1.faces()[0],sh1.faces()[3]])
s10=thicken_shell(sh1,-30,mitre=True,light=True)
e2 = [s10.edges()[i] for i in [39, 40, 41, 43, 42, 44, 50, 49, 3]]  # <- probe list tool: e2
s11 = round_creases(s10, e2, 30)

e3 = [s11.edges()[i] for i in [68, 69, 73, 66, 70, 74, 67, 71, 20]]
s12 = round_creases(s11, e3, 20)
e4 = [s12.edges()[i] for i in [108, 72, 68, 73, 78, 77, 79, 80, 102, 109, 22, 21, 15, 20, 19]]  # <- probe list tool: e4
s13 = round_creases(s12, e4, 12)
e5 = [s13.edges()[i] for i in [53, 71, 74, 101, 52, 76, 102, 124, 128, 135]]  # <- probe list tool: e5
s14=round_creases(s13,e5,12)
e6 = [s14.edges()[i] for i in [74, 13]]  # <- probe list tool: e6
s14 = fillet_variable(s14, e6, 10)  # <- probe variable fillet: e6
e7 = [s14.edges()[i] for i in [109, 103, 99, 94, 81]]  # <- probe list tool: e7
s14 = fillet_variable(s14, e7, 12)  # <- probe variable fillet: e7
f5 = [s14.faces()[i] for i in [82, 88, 84, 85, 71, 47, 22, 78, 51, 68, 44]]  # <- probe list tool: f5
f5=shell_from_faces(f5)
pl1=swp_surf(plane([0,-1,0]@rt(30),intercept=[700,0,0]))
pad1=surface_line_vector(bspline_closed(equidistant_pathc( pad1_3d,15),3,50),a_(pad1_normal)*-150)
pad1=split(translate(a_(pad1_normal)*-15,split(pad1,f5,'bottom')),f5,'top')
e8 = [pad1.edges()[i] for i in [4, 1]]  # <- probe list tool: e8
pad1 = fillet(pad1, e8, 5)  # <- probe fillet tool: e8
pl2=swp_surf(plane_from_equation([0,-1,0,0]))
pad2=swp(surface_line_vector(bspline_closed( equidistant_pathc( pad2_3d,25),3,100),[0,50,0]))
e9 = [pad2.edges()[i] for i in [2, 4]]  # <- probe list tool: e9
pad2 = fillet(pad2, e9, 5)  # <- probe fillet tool: e9
pl3=swp_surf(plane([-1,0,0]@rt(30), intercept=[220,0,0]))
pad3=swp(surface_line_vector(bspline_closed( equidistant_pathc( pad3_3d, 20),3,100),a_(pad3_normal)*-100))
pad3=split(translate(a_(pad3_normal)*-20,split(pad3,f5,'bottom')),f5,'top')
e10 = [pad3.edges()[i] for i in [1, 4]]  # <- probe list tool: e10
pad3 = fillet(pad3, e10, 5)  # <- probe fillet tool: e10
pl4=swp_surf(plane_from_equation([-1,0,0,-25]))
pad4=equidistant_pathc(pad4_3d,20)
removePointsFromLine(pad4,[7,6,5,17,18,19])
pad4=offset_3d(flip(pad4[:5]+flip(pad4[5:])),-50)
removePointsFromLine(pad4,[9,13])
pad4=swp(surface_line_vector(bspline_closed(pad4,3,100),[25,0,0]))
e11 = [pad4.edges()[i] for i in [4, 2]]  # <- probe list tool: e11
pad4 = fillet(pad4, e11, 5)  # <- probe fillet tool: e11
pad5=surface_line_vector(bspline_closed(equidistant_pathc( translate(a_(pad5_normal)*-30,pad5_3d),20),3,100),a_(pad5_normal)*100)
pad5=swp(split(translate(a_(pad5_normal)*20,split(pad5,f5,'bottom')),f5,'top'))
e12 = [pad5.edges()[i] for i in [4, 1]]  # <- probe list tool: e12
pad5 = fillet(pad5, e12, 5)  # <- probe fillet tool: e12
pad6=mirror_surface(pad5,[0,0,1],[0,0,0])
s15=union([s14,pad1,pad2,pad3,pad4,pad5,pad6])
show(s15)
# export_step(s15,'c:/sanpycadm/car_seat.step')