"""Five dot-art hand studies. All share the original globe and ring frames."""
from globe_grips import grip,sphere,encode,segment,W,H,lru_cache
from math import hypot
NAMES=('Inversion','Thorn','Raptor','Marionette','Beldam')
CENTERS=((35,27),(35,27),(32,31),(34,42),(32,36))
# Each path runs from the palm along one articulated digit to a fine curved tip.
POSES={
2:[[(33,75,10),(33,59,10),(46,53,7)],
[(28,60,7),(15,53,5),(9,40,3.8),(11,29,2),(15,24,.5)],
[(43,55,6),(58,49,4),(65,36,2.8),(64,27,1.5),(60,21,.45)],
[(41,53,5),(54,44,4),(58,32,2.6),(55,22,1.5),(50,17,.5)],
[(36,55,5),(46,42,3.7),(49,32,2.4),(45,24,1.2),(41,22,.45)],
[(28,55,4),(33,46,3),(34,39,2),(30,33,.45)]],
3:[[(74,59,9),(62,47,8),(60,32,6)],
[(63,48,6),(49,58,4),(32,60,3),(21,53,1.7),(18,47,.45)],
[(61,38,5),(61,18,4),(49,6,3),(34,3,1.4),(25,6,.45)],
[(60,38,4),(53,17,3.5),(38,10,3),(25,13,1.7),(19,21,.45)],
[(59,40,3.5),(48,25,3),(35,20,2.4),(25,24,1.5),(21,31,.45)],
[(57,44,3),(46,36,2.7),(34,34,2),(27,41,.45)]],
4:[[(64,-3,7),(57,10,5),(47,17,4)],
[(49,12,3),(30,6,2.8),(11,16,2.4),(4,37,1.6),(8,48,.4)],
[(51,14,3.5),(32,13,2.6),(17,24,2.3),(15,43,1.3),(20,53,.4)],
[(54,16,3),(39,19,2.6),(29,30,2.2),(30,46,1.3),(35,52,.4)],
[(57,15,3),(47,24,2.3),(43,33,1.8),(46,44,.45)],
[(59,11,4),(67,26,3),(65,44,2),(56,56,1.3),(48,58,.4)]],
5:[[(72,74,4),(65,62,3),(61,50,2.5)],
[(66,62,2.2),(69,39,1.8),(60,16,1.6),(39,3,1.3),(17,6,1),(5,14,.45)],
[(66,64,2.3),(61,37,1.9),(49,14,1.8),(28,9,1.4),(12,19,1.1),(4,36,.45)],
[(64,63,2),(54,37,1.9),(38,18,1.7),(21,23,1.3),(13,39,.9),(14,48,.4)],
[(63,61,2),(48,41,1.6),(33,31,1.5),(22,37,1.1),(18,48,.4)],
[(66,65,2.6),(49,55,2.2),(31,53,1.8),(15,61,1.2),(7,69,.4)]]}
@lru_cache(None)
def claw(n):
    if n==1:return {(x,71-y):v for (x,y),v in grip(1).items()}
    out={}
    for j,path in enumerate(POSES[n]):
        for x in range(max(0,int(min(a-r for a,b,r in path))-1),min(W,int(max(a+r for a,b,r in path))+2)):
            for y in range(max(0,int(min(b-r for a,b,r in path))-1),min(H,int(max(b+r for a,b,r in path))+2)):
                dist=min(segment(x,y,a,b) for a,b in zip(path,path[1:]))
                if dist>0:continue
                val=10 if dist>-.84 else 8
                if j and dist>-.7 and (x,y) in out:val=-1
                if n==5 and dist< -1.38:val=-1
                out[x,y]=val
        if j and n>=3:
            for a,b,r in path[1:-2]:
                for x in range(a-3,a+4):
                    for y in range(b-3,b+4):
                        d=hypot(x-a,y-b)
                        if d<min(3,r+.55):out[x,y]=7 if d==0 and n>=4 else 8 if d<1.6 else 10
    return out

def pixels(n,i):
    cx,cy=CENTERS[n-1];p={(cx+x,cy+y):v for (x,y),v in sphere(i).items()}
    p.update(claw(n));return {k:v for k,v in p.items() if v>=0}

def rows(n,i):return encode(pixels(n,i),0,H)
