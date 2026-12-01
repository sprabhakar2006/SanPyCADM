
s1=rot('x90',sec1)
s2=swp(surface_line_vector(s1,[0,150,0]))
s3=swp(surface_line_vector(sec2_3d,[0,0,-6]))
s4=difference(s2,s3)
s5=swp(surface_line_vector(sec3_3d,a_(sec3_normal)*-6,1))
s6=difference(s4,s5)
s7=swp(surface_line_vector(sec4_3d,a_(sec4_normal)*5.5,1))
s8=difference(s6,s7)
e4 = [s8.edges()[i] for i in [40, 41, 39]]  # <- probe list tool: e4
s8 = fillet(s8, e4, 1.5)  # <- probe fillet tool: e4
e2 = [s8.edges()[i] for i in [20, 22, 18]]  # <- probe list tool: e2
s8 = fillet(s8, e2, 2)  # <- probe fillet tool: e2
e3 = [s8.edges()[i] for i in [66, 59, 54, 56, 63, 57, 50, 52]]  # <- probe list tool: e3
s8 = fillet(s8, e3, 2)  # <- probe fillet tool: e3
e1 = [s8.edges()[i] for i in [0]]  # <- probe list tool: e1
s8 = fillet_variable(s8, e1, 2)  # <- probe variable fillet: e1
e5 = [s8.edges()[i] for i in [70]]  # <- probe list tool: e5
s8 = fillet_variable(s8, e5, 2)  # <- probe variable fillet: e5
show(s8)