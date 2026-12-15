"""Five short-grip studies on the Gravity 74 x 72 dot canvas."""
from functools import lru_cache
from math import tau,cos,sin,sqrt,pi
from gravity_dots import encode,segment,W,H
NAMES=('Meridian','Cradle','Horizon','Sanctuary','Offering')
CENTERS=((35,44),(35,27),(43,35),(36.5,27),(39,27))
RX,RY=24,23

@lru_cache(maxsize=5)
def grip(n):
    # Polylines with tapered round ends, layered palm first, short fingers last.
    pieces=[]
    def stroke(*points):pieces.append(points)
    if n==1:
        stroke((30,-3,10),(30,8,10),(37,13,8),(52,18,5))
        stroke((30,11,8),(18,18,6),(10,28,4),(9,41,3))
        stroke((48,17,5),(61,24,3.7),(66,36,2.3))
        stroke((43,15,5),(55,22,4),(60,31,3.3),(61,42,2.6))
        stroke((36,15,4.7),(48,21,4),(54,30,3.4),(55,43,2.8))
        stroke((29,15,4.8),(40,20,4.3),(47,27,3.5),(49,36,2.9))
    if n==2:
        stroke((25,75,10),(29,61,11),(44,56,9),(55,49,6))
        stroke((51,51,5),(63,41,3),(69,31,2.4))
        stroke((48,54,5),(59,43,4),(64,28,2.6))
        stroke((42,55,5),(54,42,4),(58,23,2.8))
        stroke((34,56,5),(47,45,4),(51,30,2.9))
        stroke((27,61,7),(15,53,5),(10,42,4),(11,32,3))
    if n==3:
        stroke((-3,43,10),(10,40,11),(16,30,9),(19,22,6))
        stroke((12,32,5),(19,15,4),(32,8,3),(43,9,2.4))
        stroke((11,36,5),(20,21,4),(32,14,3.5),(44,14,2.7))
        stroke((12,39,5),(23,28,4),(34,22,3.2),(42,22,2.7))
        stroke((10,42,5),(21,36,4),(32,32,3))
        stroke((9,44,7),(21,54,6),(32,59,4),(44,57,3))
    if n==4:
        for sign in (1,-1):
            def arm(*points):stroke(*[((x if sign==1 else 73-x),y,r) for x,y,r in points])
            arm((23,75,7),(23,60,8),(15,52,6),(8,42,4))
            arm((13,50,4),(6,38,3),(5,26,2.4))
            arm((17,52,4),(11,36,3),(11,20,2.6))
            arm((21,57,5),(16,44,3.6),(17,30,2.6))
            arm((21,59,5),(25,52,4),(31,47,2.6))
    if n==5:
        stroke((-3,65,8),(11,60,8),(22,56,8),(38,56,7),(52,54,5))
        stroke((40,55,4),(56,48,3),(65,37,2.5))
        stroke((44,56,4),(58,52,3.2),(69,42,2.5))
        stroke((43,59,3.7),(57,56,3),(69,49,2.3))
        stroke((39,61,3),(54,60,2.7),(64,57,2))
        stroke((13,56,5),(20,46,4.6),(30,40,3))
    result={}
    for j,points in enumerate(pieces):
        for x in range(max(0,int(min(a-r for a,b,r in points))),min(W,int(max(a+r for a,b,r in points))+2)):
            for y in range(max(0,int(min(b-r for a,b,r in points))),min(H,int(max(b+r for a,b,r in points))+2)):
                d=min(segment(x,y,a,b) for a,b in zip(points,points[1:]))
                if d<=0:
                    if d>-.85 and (x,y) in result:result[x,y]=-1
                    else:result[x,y]=10 if d> -1.05 else 9 if d> -2.4 or (j and y%4==0) else 8
    return result

@lru_cache(maxsize=60)
def sphere(i):
    p={};angle=tau*i/60
    def dot(x,y,c):p[round(x),round(y)]=c
    for f in (-.64,-.33,0,.33,.64):
        r=sqrt(1-f*f)
        for j in range(100):
            u=j/49.5-1;dot(RX*r*u,RY*f+2*r*sqrt(max(0,1-u*u)),1)
    for j in range(10):
        a=angle+j*tau/10
        if cos(a)<0:continue
        for k in range(120):
            t=pi*k/119;dot(RX*sin(t)*sin(a),RY*cos(t),2 if j else 3)
    for j in range(360):
        t=tau*j/360;dot(RX*cos(t),RY*sin(t),3 if sin(t)<0 else 2)
    # Slim inclined ring goes behind the globe and underneath the gripping fingers.
    for j in range(480):
        t=tau*j/480;a,b,c=cos(t),sin(t)*.408,sin(t)*.913
        x=31*(a*cos(angle)+c*sin(angle));z=c*cos(angle)-a*sin(angle);y=-28*(b*.995-z*.1)
        if z<0 and (x/RX)**2+(y/RY)**2<=1:continue
        dot(x,y,6 if z>.7 else 5 if z>0 else 4)
    x=31*sin(angle)*.913;z=cos(angle)*.913;y=-28*(.408*.995-z*.1)
    if z>0 or (x/RX)**2+(y/RY)**2>1:
        for dx,dy in ((0,0),(1,0),(-1,0),(0,1),(0,-1)):dot(x+dx,y+dy,7)
    return p


def pixels(n,i):
    cx,cy=CENTERS[n-1];cx=int(cx)
    p={(x+cx,y+cy):v for (x,y),v in sphere(i).items() if 0<=x+cx<W}
    p.update(grip(n));return {k:v for k,v in p.items() if v>=0}


def rows(n,i):return encode(pixels(n,i),0,H)
