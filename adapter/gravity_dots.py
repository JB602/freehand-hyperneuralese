"""Dot studies: original Gravity pose, drawn at two columns by four rows per cell."""
from math import sin,cos,tau,pi,sqrt,hypot
from functools import lru_cache
import sys, os, time

W,H=74,72
NAMES=('Gravity','Silk','Blueprint','Atlas','Pulse','Halo','Mecha','Drift','Facet','Stardust')
# left knuckle x, knuckle heights, index base, wrist, thumb tip, thickness
POSES=(
 (13,(47,44,41),36,31,(52,45),1),
 (17,(47,45,43),32,20,(52,49),.76),
 (11,(45,43,41),37,33,(55,42),1.04),
 (10,(46,43,40),36,28,(54,43),1.16),
 (14,(49,46,43),37,36,(52,40),.91),
 (14,(45,44,43),37,27,(57,48),.94),
 (10,(46,43,40),36,31,(53,42),1.05),
 (14,(50,45,41),40,42,(54,39),.82),
 (12,(44,42,40),36,26,(53,43),.95),
 (11,(49,45,42),36,33,(55,42),.98),
)
DARK=('#3e99b1','#5ed4d7','#a0f2e7','#d2fff4','#946dd2','#c595ff','#efd8ff','#ffdf79','#596e90','#839cbd','#bcd1e4','#63e0d6')
LIGHT=('#206e82','#167b84','#125f66','#053e46','#9764ad','#7239a0','#572180','#995100','#536280','#21334f','#101e34','#137774')
BITS=((1,8),(2,16),(4,32),(64,128))

def segment(x,y,a,b):
    ax,ay,r=a; bx,by,s=b; dx,dy=bx-ax,by-ay
    t=max(0,min(1,((x-ax)*dx+(y-ay)*dy)/max(1,dx*dx+dy*dy)))
    return hypot(x-ax-t*dx,y-ay-t*dy)-r-(s-r)*t

@lru_cache(maxsize=10)
def palm(n):
    left,tops,base,wrist,tip,w=POSES[n-1];cx=36.5;v=(base-left)/3
    lines=[]
    def path(*nodes):lines.extend(zip(nodes,nodes[1:]))
    mid=(left+base)/2
    path((wrist,75,7*w),(mid+3,63,8.2*w),(mid,56,9*w))
    path((left+3,54,5*w),(mid,56,9*w),(base,54,5.2*w))
    path((cx,32+3*w,3.15*w),(cx+(base-cx)*.44,42,3.15*w),(base,53,4.4*w))
    tx,ty=tip
    path((mid+6,59,6*w),(base+6,55,4.5*w),(tx,ty,2.8*w))
    digits=[]
    for j,t in enumerate(tops):
        fx=left+v*j
        r=min(v*.47,(3.1+j*.44)*w)
        a,b=(fx,t+r,r),(fx+.6,50+j*.45,r-.22)
        digits.append((a,b));path(a,b,(fx+2,55,3.7*w))
    def crease(*pts):return min(segment(x,y,(*a,.58),(*b,.58)) for a,b in zip(pts,pts[1:]))<0
    pixels={}
    for y in range(32,H):
        for x in range(3,66):
            d=min(segment(x,y,a,b) for a,b in lines)
            if d>.06:continue
            finger=min(segment(x,y,a,b) for a,b in digits)
            edge=d> -1.1
            # Negative-space lines separate the fingertips, palm, thumb and index joints.
            if not edge and (-.90<finger<.38 or crease((base+7,52),(base+1,56),(base-1,60))):continue
            if not edge and abs(y-41)<.1 and abs(x-(cx+(base-cx)*.44))<1.95*w:continue
            if not edge and crease((mid-6,58),(mid,60),(mid+3,60)):continue
            ink=10 if edge else (9 if finger<0 or y<45 else 8)
            if n==2 and not edge and (x+y)%3==0:continue
            if n==3 and not edge:
                if d< -2 and finger< -1.6:continue
                if d< -2 and finger>=0 and (x+y)%8 and (x-y)%8:continue
            if n==4:ink=10 if edge else 9
            if n==5 and not edge:
                if (x+y)%4:continue
            if n==6 and not edge and not (-3.6<d<-2.5 or -2.6<finger<-1.6):continue
            if n==7:
                if not edge and (y in (39,45,56,64,67) or (x==base and y>48)):continue
                if abs(x-mid-3)+abs(y-58)<3 or y==66:ink=11
            if n==8 and not edge and y>53 and (x-y//2)%5 in (0,1):continue
            if n==9 and not edge:
                if crease((mid-12,52),(mid+2,63),(base+4,52)) or crease((mid+2,63),(mid-1,72)):continue
                if x<mid and (x-y)%3==0:continue
            if n==10 and not edge:
                if ((x*31+y*17+x*y*13)%101)<57:continue
                ink=11 if (x+3*y)%7==0 else 9
            pixels[x,y]=ink
    if n==10:
        for x,y in [(6,46),(11,41),(15,39),(47,39),(49,35),(58,53),(54,58),(10,61),(14,65),(44,66),(50,64)]:pixels[x,y]=11
    pixels[36,32]=pixels[37,32]=10
    return pixels

@lru_cache(maxsize=60)
def globe(i):
    # Axis 04 v2 geometry, resampled on a 2 x 4 dot grid. Same spin and ring in all studies.
    p={};cx=36.5;cy=16;rx=16.32;ry=14.832;theta=tau*i/60;tilt=.42
    def place(x,y,ink):
        x,y=round(x),round(y)
        if 0<=x<W and 0<=y<32:p[x,y]=ink
    for j in range(400):
        t=tau*j/400
        place(cx+rx*cos(t),cy+ry*sin(t),3 if sin(t)<-.34 else 2)
    for f in [-.54,0,.54]:
        for j in range(120):
            u=2*j/119-1
            place(cx+rx*sqrt(1-f*f)*u,cy+ry*f+1.55*sqrt(1-u*u),1)
    for k in range(8):
        a=theta+k*pi/4
        if cos(a)<=0:continue
        for j in range(130):
            t=pi*j/129
            place(cx+rx*sin(t)*sin(a),cy+ry*cos(t),3 if k==0 else 1)
    for front in (False,True):
        for j in range(440):
            t=tau*j/440;a=cos(t);b=sin(t)*sin(tilt);c=sin(t)*cos(tilt)
            x=a*cos(theta)+c*sin(theta);z=c*cos(theta)-a*sin(theta)
            if front!=(z>=0):continue
            xx,yy=26.88*x,-24.192*(b*.995-z*.1)
            if not front and (xx/rx)**2+(yy/ry)**2<=1:continue
            place(cx+xx,cy+yy,6 if z>.7 else 5 if front else 4)
    z=cos(theta)*cos(tilt);x=26.88*sin(theta)*cos(tilt);y=-24.192*(sin(tilt)*.995-z*.1)
    if z>0 or (x/rx)**2+(y/ry)**2>1:
        for dx,dy in [(0,0),(0,1),(0,-1),(-1,0),(1,0)]:place(cx+x+dx,cy+y+dy,7)
    return p


def encode(pixels,offset,height):
    rows=[]
    for y in range(offset,offset+height,4):
        row=[]
        for x in range(0,W,2):
            bits=0;ink=0
            for j in range(4):
                for k in range(2):
                    value=pixels.get((x+k,y+j))
                    if value is not None:bits |= BITS[j][k];ink=max(value,ink)
            row.append((chr(0x2800+bits) if bits else ' ',ink))
        rows.append(row)
    return rows

@lru_cache(maxsize=60)
def top(i):return encode(globe(i),0,32)
@lru_cache(maxsize=10)
def bottom(n):return encode(palm(n),32,40)


def ascii_only(n,i=12):
    pixels=globe(i)|palm(n)
    return '\n'.join(''.join('. ' if (x,y) in pixels else '  ' for x in range(W)).rstrip() for y in range(H))


def main():
    import argparse,select,shutil,tty,termios
    from freehand import style
    args=argparse.ArgumentParser(description='Gravity dot previews. 1-9, 0 for 10. No saved settings are changed.')
    args.add_argument('number',nargs='?',type=int,default=1,choices=range(1,11))
    args.add_argument('--ascii',action='store_true',help='static, period-only ASCII output')
    args.add_argument('--light',action='store_true')
    args.add_argument('--grips',action='store_true',help='five large-globe hand studies')
    args.add_argument('--veil',action='store_true',help='five eerie grip variations')
    args.add_argument("--night", action="store_true",help="clockwise Beldam studies")
    opt=args.parse_args();n=opt.number
    if opt.veil or opt.night:opt.grips=True
    names=NAMES
    if opt.grips:
        from pathlib import Path
        sys.path.insert(0,str(Path(__file__).resolve().parent))
        if opt.night:import night_grips as grips
        elif opt.veil:import veil_grips as grips
        else:import globe_grips as grips
        names=grips.NAMES
        if n>5:args.error('grips: choose 1 through 5')
        if opt.ascii:
            pts=grips.pixels(n,12)
            return print('\n'.join(''.join('. ' if (x,y) in pts else '  ' for x in range(W)).rstrip() for y in range(H)))
    if opt.ascii:return print(ascii_only(n))
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        return print('\n'.join(''.join(ch for ch,_ in line) for line in (grips.rows(n,12) if opt.grips else top(12)+bottom(n))))
    colors=LIGHT if opt.light or style.detect(None)=='light' else DARK
    def ansi(ink):return '\033[38;2;%d;%d;%dm'%tuple(bytes.fromhex(colors[ink][1:])) if 'NO_COLOR' not in os.environ else ''
    def paint(rows):
        out=[]
        for line in rows:
            last=None;s=''
            for ch,ink in line:
                if ch!=' ' and ink!=last:s+=ansi(ink);last=ink
                s+=ch
            out.append(s+'\033[0m')
        return out
    skies=[] if opt.grips else [paint(top(i)) for i in range(60)]
    @lru_cache(maxsize=300)
    def scene(n,i):return paint(grips.rows(n,i))
    shapes={};fd=sys.stdin.fileno();old=termios.tcgetattr(fd)
    pause=False;phase=12.;speed=1.;last=time.monotonic();previous=None
    try:
        tty.setcbreak(fd);sys.stdout.write('\033[?1049h\033[?25l')
        while True:
            now=time.monotonic()
            if not pause:phase=(phase+30*(now-last)*speed)%60
            last=now;cols,lines=shutil.get_terminal_size();size=(cols,lines,n,pause,speed)
            changed=size!=previous;previous=size
            if not opt.grips and n not in shapes:shapes[n]=paint(bottom(n))
            if cols<39 or lines<21:
                out=['\033[H\033[J'+('Resize to 39 x 21    Q quit'[:max(cols-1,0)])] if changed else []
            else:
                y=1+(lines-21)//2;x=1+(cols-37)//2
                def heading(row,s):return f'\033[{row};{1+(cols-len(s))//2}H'+ansi(2)+s+'\033[0m'
                out=[]
                if changed:
                    out=['\033[2J',heading(y,f'{n:02} / {len(names)}    {names[n-1]}    '+('PAUSED' if pause else f'{speed:g}x')),heading(y+20,'1-5  Space pause  +/-  Q quit' if opt.grips else '1-9  0=10  Space pause  +/-  Q quit')]
                for j,row in enumerate(scene(n,int(phase)) if opt.grips else skies[int(phase)]+(shapes[n] if changed else [])):
                    out.append(f'\033[{y+1+j};{x}H'+row)
            sys.stdout.write(''.join(out));sys.stdout.flush()
            if select.select([fd],[],[],.2 if pause else 1/30)[0]:
                key=os.read(fd,1).lower()
                if key in (b'q',b'\x1b',b'\x04',b''):break
                if key.isdigit() and (int(key) or 10)<=len(names):n=int(key) or 10
                if key==b' ':pause=not pause
                if key==b'r':speed=-speed
                if key in (b'+',b'=') and abs(speed)<2:speed*=2
                if key==b'-' and abs(speed)>.25:speed/=2
    except KeyboardInterrupt:pass
    finally:
        termios.tcsetattr(fd,termios.TCSADRAIN,old);sys.stdout.write('\033[0m\033[?25h\033[?1049l');sys.stdout.flush()

if __name__=='__main__':main()
