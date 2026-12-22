w1=rot('y90',helix(10,10,5,5))
p1=c23(circle(15,s=361))
w2=extrude_wave2path(w1,p1)

show(p_line3d(w2,3,1))
