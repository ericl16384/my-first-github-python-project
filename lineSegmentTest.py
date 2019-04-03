def lineIntersection(line1,line2):
    if line1 == line2:
        return True
        
    box1 = (
        min(line1[0][0],line1[1][0]),
        max(line1[0][0],line1[1][0]),
        min(line1[0][1],line1[1][1]),
        max(line1[0][1],line1[1][1])
        )
    box2 = (
        min(line2[0][0],line2[1][0]),
        max(line2[0][0],line2[1][0]),
        min(line2[0][1],line2[1][1]),
        max(line2[0][1],line2[1][1])
        )

    print(box1)
    print(box2)

    #Check if intersecting boxes, and if so do stuff shown below

    
    xdiff = (line1[0][0] - line1[1][0],line2[0][0] - line2[1][0])
    ydiff = (line1[0][1] - line1[1][1],line2[0][1] - line2[1][1])

    def det(a,b):
        return a[0]*b[1]-a[1]*b[0]

    div = det(xdiff,ydiff)
    if div == 0:
        return None

    d = (det(*line1),det(*line2))
    x = det(d,xdiff)/div
    y = det(d,ydiff)/div
    return x,y

A = (-1,0)
B = (1,0)
C = (5,1)
D = (5,-1)

##A = (1000,.1)
##B = (-1000,-.1)
##C = (1,0)
##D = (-1,0)

lineIntersection((A, B), (C, D))
