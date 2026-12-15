"""Axis 04: one rigid globe + tilted orbit, balanced on a fixed index fingertip."""
from functools import lru_cache
from math import cos, sin, sqrt, tau, pi

N = 60
WIDTH = 37
# Apply the same affine transform to the sphere, its orbit and the satellite.
# Vertical aspect is relative to the already reduced diameter, before cell rounding.
SCALE, ASPECT = .80, .90
RX, RY = 10.2 * SCALE, 5.15 * SCALE * ASPECT
OX, OY = 16.8 * SCALE, 8.4 * SCALE * ASPECT
CX, CY = WIDTH // 2, 3.5
HAND = (
    '                 .#.',
    '                 |#|',
    '                 |~|',
    '                 |#|.--.',
    '             .--.|#|###|.-.',
    '            /##`.##|###|##|#.',
    "            \\###\\###`--'`-'`'",
    '             \\###\\#########/',
    "              `-##`----##.-'",
    '                 ########',
)
# Scanlines are symmetric about the half-row equator.
EDGE = (3, 6, 8, 8, 8, 8, 6, 3)
OUTLINE = ((".-----.", ""), (".-'", "'-.") , ('/', '\\'), ('|','|'),
           ('|','|'), ('\\','/'), ("'-.",".-'"), ("'-----'", ""))
PALETTE = (
    ('#32899f','#55c4cf','#8deae5','#cbfffa','#8e67bf','#c39bff','#f2dcff','#fff4b0','#9cadc6','#7387a5','#26354c'),
    ('#408797','#117785','#00616f','#004457','#8562b3','#723bb2','#54238e','#b35000','#202738','#121c2d','#465371'),
)


@lru_cache(maxsize=N)
def frame(number):
    # A single yaw rotates the basketball seams and the inclined circular orbit.
    angle = tau * number / N
    yaw = cos(angle), sin(angle)
    tilt = .42
    grid = [[(' ',0)]*WIDTH for _ in range(len(EDGE))]
    def put(x,y,ch,tone):
        if 0 <= x < WIDTH and 0 <= y < len(EDGE):
            grid[y][x] = ch, tone
    for y,radius in enumerate(EDGE):
        style = 3 if y < 2 else (2 if y < 5 else 1)
        left,right = OUTLINE[y]
        for j,ch in enumerate(left):put(CX-radius+j,y,ch,style)
        for j,ch in enumerate(right):put(CX+radius-len(right)+1+j,y,ch,style)
        if not right:continue
        if y in (2,5):
            for x in range(CX-radius+1,CX+radius):put(x,y,'-',1 if y==2 else 0)
        section = sqrt(1-((y-CY)/RY)**2)
        for k in range(8):
            longitude = angle + k*pi/4
            if cos(longitude) <= 0:continue
            u = sin(longitude)
            x = round(RX*section*u)
            if abs(x) > radius-len(left):continue
            dx = -u*(y-CY)*RX/(RY*RY*section)
            ch = '+' if y in (2,5) else ('|' if abs(dx)<.42 else '\\' if dx>0 else '/')
            put(CX+x,y,ch,3 if k==0 else 2 if cos(longitude)>.45 else 1)
    # Project samples into character cells. Sub-cell height picks punctuation.
    # Depth-test the far arc against the globe. Highlight follows one point on the ring.
    orbit = {}
    for i in range(480):
        phi = tau*i/480
        a,b,c = cos(phi), sin(phi)*sin(tilt), sin(phi)*cos(tilt)
        x,z = a*yaw[0]+c*yaw[1], c*yaw[0]-a*yaw[1]
        px = CX + OX*x
        py = CY - OY*(b*.995 - z*.1)
        # The lowest fraction of the front ring is an underscore in the
        # penultimate row, never the ball's contact point on the finger.
        ix,iy = round(px), min(len(EDGE)-2,round(py))
        if not 0 <= iy < len(EDGE) or (z<=0 and abs(ix-CX)<=EDGE[iy]):continue
        # Prefer the closest arc and the most central sample in each occupied cell.
        score = (z>0, -abs(px-ix)-.36*abs(py-iy))
        if (ix,iy) not in orbit or score > orbit[ix,iy][0]:
            orbit[ix,iy] = score,py-iy,z,phi
    for (x,y),(_,f,z,phi) in orbit.items():
        if z<0:ch,tone = ("'" if f<-.18 else '.' if f>.18 else '-'),4
        else:
            ch = "'" if f<-.26 else '`' if f<-.10 else '-' if f<.14 else ',' if f<.32 else '_'
            tone = 6 if z>.72 else 5
        put(x,y,ch,tone)
    # One gold satellite is locked to the very same meridian throughout the spin.
    x=round(CX+OX*yaw[1]*cos(tilt));z=yaw[0]*cos(tilt)
    y=round(CY-OY*(sin(tilt)*.995-z*.1))
    if z>0 or abs(x-CX)>EDGE[y]:put(x,y,'*',7)
    for line in HAND:
        grid.append([(c,9 if c=='#' else 8) for c in line.ljust(WIDTH)])
    return tuple(tuple(line) for line in grid)


@lru_cache(maxsize=2*N)
def rich_frame(number,light,pose=None):
    from rich.text import Text
    from rich.style import Style
    colors=PALETTE[light]
    styles=[Style(color=c,bold=True,bgcolor=colors[10] if i==9 else None) for i,c in enumerate(colors)]
    rows=[]
    matrix = frame(number)
    if pose:
        from axis_hands import hand
        matrix = matrix[:len(EDGE)] + tuple(tuple((ch,9 if ch=='#' else 8) for ch in line.ljust(WIDTH)) for line in hand(pose))
    for line in matrix:
        row=Text()
        for ch,i in line:row.append(ch,styles[i] if ch!=' ' else None)
        rows.append(row)
    return rows


def animate(app, block, set_phase):
    """The live banner is only animated on an idle, empty welcome screen."""
    import threading, time
    if not block.redraw or not getattr(app, 'logc', None) or app.agent.items:
        return
    app._axis_banner = block
    def spin():
        start = time.monotonic()
        while getattr(app,'_axis_banner',None) is block and not app.busy and not app.agent.items:
            time.sleep(1/20)
            prompt = getattr(getattr(app, 'prompt', None), 'app', None)
            if not prompt or not prompt.is_running or app.asking or app.log.offset:
                continue
            if app.c.width < 69 or app.c.height < 22:
                continue
            with app.logc.lock:
                if app.busy or app.agent.items or not app.logc.blocks or block not in app.logc.blocks[0][0]:
                    return
                set_phase(int((time.monotonic() - start)*30) % N)
                block.changed()
    threading.Thread(target=spin, name='hn-axis', daemon=True).start()


def preview(light=False, hand_number=None):
    """A model-free terminal loop; only this preview reads single-key controls."""
    import sys, time, tty, termios, select, shutil, os
    from rich.console import Console
    from rich.text import Text
    from freehand import style
    from axis_hands import HANDS
    def rows(index):
        return rich_frame(index, light, hand_number)
    console=Console()
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        console.print(*rows(12),sep='\n')
        return
    light=light or style.detect(None)=='light'
    primary='#00616f' if light else '#92ede7'
    dim='#4b526e' if light else '#a2b1cb'
    def ansi(row):
        return ''.join(s.style.render(s.text,color_system=console._color_system) if s.style and console.color_system else s.text for s in console.render(row) if s.text!='\n')
    slides={}
    def render(index, speed, paused):
        cols,lines=shutil.get_terminal_size()
        if cols<WIDTH+2 or lines<20:
            return '\033[H\033[J'+('Enlarge to 39 x 20, Q to quit'[:max(0,cols-1)])
        top=max(1,1+(lines-23)//2)
        if index not in slides:slides[index]=[ansi(row) for row in rows(index)]
        def center(text):return ' '*max(0,(cols-len(text))//2)
        def line(y,text,color):return f'\033[{y};1H\033[2K'+center(text)+ansi(Text(text,style='bold '+color))
        header='AXIS   /   04     ' + ('PAUSED' if paused else f'{abs(speed):g}x   '+('>>' if speed>0 else '<<'))
        if hand_number:
            header = f'{hand_number}/5   {HANDS[hand_number-1][0]}   ' + ('PAUSED' if paused else f'{abs(speed):g}x')
        out=[line(top,header,primary)]
        at=top+(2 if lines>=22 else 1)
        for k,row in enumerate(slides[index]):
            out.append(f'\033[{at+k};{(cols-WIDTH)//2+1}H'+row)
        controls='Space pause   +/- speed   R reverse   Q exit' if cols>46 else 'Space pause  +/- speed  R flip  Q quit'
        if hand_number: controls='1-5 hand   Space pause   Q exit'
        out.append(line(at+len(HAND)+len(EDGE)+(lines>=22),controls,dim))
        return ''.join(out)
    speed=1.;paused=False;phase=12.;last=time.monotonic();prev=None
    fd=sys.stdin.fileno();state=termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        sys.stdout.write('\033[?1049h\033[?25l\033[2J')
        while True:
            now=time.monotonic()
            if not paused:phase=(phase+(now-last)*30*speed)%N
            last=now
            size=shutil.get_terminal_size()
            if prev!=size:sys.stdout.write('\033[2J');prev=size;slides.clear()
            sys.stdout.write(render(int(phase),speed,paused));sys.stdout.flush()
            if select.select([fd],[],[],.15 if paused else 1/30)[0]:
                key=os.read(fd,1).decode('ascii', errors='replace').lower()
                if key in ('q','\x1b','\x04',''):break
                if key in '12345':
                    hand_number=int(key);slides.clear()
                if key==' ':paused=not paused
                if key=='r':speed*=-1
                if key in ('+','=') and abs(speed)<2:speed*=2
                if key=='-' and abs(speed)>.25:speed/=2
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(fd,termios.TCSADRAIN,state)
        sys.stdout.write('\033[0m\033[?25h\033[?1049l');sys.stdout.flush()
