sec=corner_radius(pts1([[-37/2,0.1,3],[37,0,3],[0,15,2],[-5,24,13.5],[-27,0,13.5],[-5,-24,2]]),20)
l1=h_lines_sec(sec,120)
path=corner_radius(pts1([[0,0],[15,0,3.5],[15,41.21]]),10)
path=rot('x90z90',path)
l2=[wrap_around(p,path) for p in l1]
l3=surface_offset(l2,2)
sol=swp(solid_from_2surfaces(l2,l3))
sol1=swp(translate(a_(sec1_normal)*.1,extrude_on_plane(sec1,sec1_plane,-4)))
sol2=translate(a_(sec2_normal)*.1,[swp(extrude_on_plane(sec2[i],sec2_plane,-4)) for i in range(2)])
sol3=difference(sol,sol1,*sol2)
e1 = [sol3.edges()[i] for i in [1, 3, 0, 5, 2, 24, 19, 17, 14, 15]]  # <- probe list tool: e1
sol3 = fillet(sol3, e1, 0.5)  # <- probe fillet tool: e1
e2 = [sol3.edges()[i] for i in [2, 20, 9, 8, 11, 10]]  # <- probe list tool: e2
sol3 = fillet_variable(sol3, e2, 0.5)  # <- probe variable fillet: e2
e3 = [sol3.edges()[i] for i in [0, 3, 18, 16, 14, 12, 17, 13, 15, 25, 27, 28, 26, 24, 19, 23]]  # <- probe list tool: e3
sol3 = fillet_variable(sol3, e3, 0.5)  # <- probe variable fillet: e3
show(sol3)
