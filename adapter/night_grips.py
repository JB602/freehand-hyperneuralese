from veil_grips import claw,sphere,encode,POSES,lru_cache
NAMES=('Beldam','Crown','Hook','Spindle','Widow')
@lru_cache(None)
def hand(n):
    if n==1:return {(72-y,x-2):v for (x,y),v in claw(5).items()}
    # Paths in clockwise orientation, root in lower left.
    tips=[
    [(8,45,19,16,35,5,53,11),(16,43,22,23,37,12,51,19),(24,46,29,30,39,20,48,27),(33,51,36,37,44,30,50,38),(42,61,56,53,64,38,60,27)],
    [(5,42,12,20,29,9,42,13),(12,45,18,25,34,16,46,22),(20,48,26,32,37,26,43,34),(29,52,34,40,42,39,44,44),(47,63,65,48,65,27,54,21)],
    [(4,42,9,13,31,4,55,9),(14,41,23,11,45,7,61,20),(24,44,35,15,54,16,62,32),(31,47,44,26,56,30,58,41),(35,62,55,58,67,44,66,30)],
    [(3,35,17,6,48,3,66,19),(11,32,26,9,52,13,65,32),(20,35,34,17,55,25,57,43),(29,42,41,29,50,37,45,49),(43,65,64,56,70,32,61,18)]][n-2]
    paths=[[(2,71,4),(10,60,4),(22,52,3)]]
    for j,(a,b,c,d,e,f,g,h) in enumerate(tips):
        r=[2.8,3.3,1.6,2.1][n-2];paths.append([(9,63,3),(11+j*4,52+j*2,r+.4),(a,b,r),(c,d,r*.86),(e,f,r*.62),(g,h,.55)])
    POSES[n+5]=paths
    return claw(n+5)
def pixels(n,i):
    p={(36+x,30+y):v for (x,y),v in sphere(i).items()};p.update(hand(n));return {k:v for k,v in p.items() if v>=0}
def rows(n,i):return encode(pixels(n,i),0,72)

@lru_cache(maxsize=120)
def banner_frame(phase,light):
    from rich.text import Text
    from gravity_dots import LIGHT,DARK
    palette=LIGHT if light else DARK
    result=[]
    for line in rows(1,phase):
        row=Text()
        for ch,ink in line:row.append(ch,palette[ink] if ch!=' ' else None)
        result.append(row)
    return result
