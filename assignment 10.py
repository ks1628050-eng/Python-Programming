(x1,y1) = (1,4)
(x2,y2) = (1,6)
(x3,y3) = (7,4)

if x1 == x2 :
    x4 = x3
elif x1 == x3 :
    x4 = x2
else :
    x4 = x1

if y1 == y2 :
    y4 = y3
elif y1 == y3 :
    y4 = y2
else :
    y4 = y1

print("The coordinates of fourth point are: (",x4,",",y4,")")