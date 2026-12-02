
s1=rot('x90',sec1)
removePointsFromLine(s1,[55,56,59,60,95,0])
s2=swp(surface_line_vector(s1,[0,150,0]))
s3=swp(surface_line_vector(sec2_3d,[0,0,-6]))
s4=difference(s2,s3)
f1 = s4.faces()[6] 
f2 = s4.faces()[12]
s5=swp(surface_line_vector(sec3_3d,a_(sec3_normal)*-6,1))
s6=difference(s4,s5)
s7=swp(surface_line_vector(sec4_3d,a_(sec4_normal)*5.5,1))
s8=difference(s6,s7)

e1 = [s8.edges()[i] for i in [46, 50, 49, 43, 44, 45, 39, 37, 22, 20, 56, 54]]  # <- probe list tool: e1
s8 = fillet(s8, e1, 2)  # <- probe fillet tool: e1
e2 = [s8.edges()[i] for i in [19, 69]]  # <- probe list tool: e2
s8 = fillet(s8, e2, 2)  # <- probe fillet tool: e2
show(s8)
# show(number_points(s1,0.5,normal=[0,-1,0]))