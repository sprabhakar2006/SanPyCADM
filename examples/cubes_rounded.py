s1=swp(linear_extrude(square(10),10))
s2=translate([0,10,0],s1)
s3=translate([10,10,0],s1)
s4=translate([0,10,10],s1)

s5=union([s1,s2,s3,s4])
e1=s5.edges()
s5=fillet(s5,e1,1)
show(s5)