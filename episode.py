# /// script
# dependencies = ["numpy", "scipy", "pillow>=10"]
# ///
"""Run with uv run episode.py. Offline by default. Pass --gemini explicitly for final speech."""
from pathlib import Path
from functools import lru_cache
from math import sin, cos, pi, ceil
import hashlib, subprocess as sp, sys, os
import numpy as np
from PIL import Image, ImageFont, ImageDraw
from scipy.io import wavfile
from scipy.signal import resample_poly
os.chdir(Path(__file__).resolve().parent)
work=Path('.episode')
work.mkdir(exist_ok=True)
def ff(*args):
    return ['ffmpeg','-loglevel','error','-y',*map(str,args)]

from resolution import settings
args, WIDTH, HEIGHT, opening = settings(episode=True)
final = args.gemini
size = f'{WIDTH}x{HEIGHT}'
scale = HEIGHT / 720

def px(n):
    return round(n*scale)

def xy(x,y):
    return round(x*WIDTH/1280),px(y)

def rect(x,y,w,h):
    return (*xy(x,y),*xy(x+w,y+h))

opening_duration = 508/24
if final:
    from narration import take, VOICES
    # Never reuse a draft opening or spend quota before checking the local renderer.
    sp.run(['ffmpeg','-version'], stdout=sp.DEVNULL, check=True)
    sp.run(['node','-e',"require('@napi-rs/canvas')"], check=True)
    assets = ['student_chibi.png','robot_mentor.png']
    assets += [f'turn/zeno_{n:04}.png' for n in range(1,85)]
    assets += [f'reveal/pose{n}.webp' for n in range(6)]
    for asset in assets:
        if not Path(asset).is_file():
            raise SystemExit(f'Missing opening asset {asset}. Use the complete repository.')
    sp.run([sys.executable,'build.py','--gemini','--height',str(HEIGHT)], check=True)
    import json
    opening_duration = ceil(json.loads(Path('timing.json').read_text())['end']*24)/24
else:
    from local_voice import flite, windows_voice

def talk(who,line):
    if final:
        path=take(VOICES[who],line)
        sr,v=wavfile.read(path)
        v=v.astype(float)
        i=np.flatnonzero(abs(v)>max(60,abs(v).max()*.009))
        v=resample_poly(v[max(0,i[0]-1200):i[-1]+1800],48000,sr)
        return v*.78/abs(v).max()
    speaker='rms' if who=='O' else 'slt'
    for a,b in [('6.3 Astra','six point three Astra'),('3D','three dee'),('Three.js','Three jay ess'),('AMD','A M D'),('API','A P I'),('ChatGPT','Chat G P T'),('AI','A I'),('OpenA I','Open A I'),('DirectX','Direct X'),('Zeno','Zee no'),('1966','nineteen sixty six'),('Sutro','Soo tro')]:
        line=line.replace(a,b)
    p=work/(hashlib.sha256((('' if flite else 'windows')+speaker+line).encode()).hexdigest()[:18]+'.wav')
    if not p.exists():
        src=work/'line.txt'
        src.write_text(line,encoding='utf8')
        if not flite:
            windows_voice(who,src,work/'temp.wav')
        else:
            sp.run(ff('-f','lavfi','-i',f'flite=textfile=.episode/line.txt:voice={speaker}', '-af','atempo=1.045',work/'temp.wav'),check=True)
        (work/'temp.wav').replace(p)
    sr,v=wavfile.read(p)
    v=v.astype(float)
    i=np.flatnonzero(abs(v)>400)
    v=resample_poly(v[max(0,i[0]-500):i[-1]+700],48000,sr)
    return v*.78/abs(v).max()

from performance import moods, sprite
from speech_motion import openings
jaws={}
fps=12
S=48000
N=S//fps
scenes=[]
f=0
for row in Path('dialogue.txt').read_text(encoding='utf8').splitlines():
    if row.startswith('#'):
        key,title,source=row[1:].split('|')
        print(key,round(f/fps+opening_duration,1),flush=True)
        lines=[]
        scenes.append((key,title,source,f,lines))
        f+=5
    elif row:
        who,line=row.split(' ',1)
        clip=talk(who,line)
        jaws[f]=openings(clip,N)
        dur=ceil(len(clip)/N)
        lines.append((f,dur,who,line,clip))
        f+=dur+4
card_start=f
print('subscribe',round(f/fps+opening_duration,1))
f+=8*fps
print('end',f/fps+opening_duration)
if args.time: sys.exit()
mix=np.zeros(f*N,dtype=np.float32)
def note(frame,hz,vol=.045,decay=8):
    n=frame*N
    q=np.arange(min(S,len(mix)-n))/S
    mix[n:n+len(q)]+=vol*np.sin(2*pi*hz*q)*np.exp(-decay*q)*(1-np.exp(-300*q))
for key,title,source,start,lines in scenes:
    for i,(at,dur,who,line,clip) in enumerate(lines):
        mix[at*N:at*N+len(clip)]+=clip
        if key=='sound' and i==0:
            for beat in (start-10,start):
                note(beat,155,.27,31)
                note(beat,752,.09,44)
        if key=='sun' and i==2:
            for hz in (184,280,371,512): note(at+dur,hz,.055,3)
    if key=='finish':
        note(lines[2][0],196,.092)
        note(lines[2][0]+3,147,.1)
    if key not in ('hook','sound'):
        note(start,523)
        note(start+2,784)
wavfile.write(work/'voice.wav',S,(np.tanh(mix*1.25)*31600).astype('int16'))
ink='#30204d'
plum='#7641bb'
pink='#ff82ba'
gold='#ffcc67'
aqua='#63e1da'
white='#ffffff'
night='#1c183e'
muted='#aea1db'
@lru_cache(None)
def font(size):
    for path in ['DejaVuSans-Bold.ttf','C:/Windows/Fonts/arialbd.ttf','/System/Library/Fonts/Supplemental/Arial Bold.ttf']:
        try: return ImageFont.truetype(path,px(size))
        except OSError: pass
    raise RuntimeError('Install DejaVu Sans Bold')
def label(x,y,s,size,c=white,anchor='mm'):
    d.text(xy(x,y),s,font=font(size),fill=c,anchor=anchor)
def box(x,y,w,h,c,r=0):
    d.rounded_rectangle(rect(x,y,w,h),px(r),c)
def oval(x,y,w,h,c):
    d.ellipse(rect(x-w,y-h,2*w,2*h),c)
def line(points,c,w=3):
    d.line([xy(*p) for p in points],fill=c,width=px(w),joint='curve')
def poly(points,c):
    d.polygon([xy(*p) for p in points],c)
def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def gradient(w,h,a,b):
    w,h=xy(w,h)
    im=Image.new('RGB',(1,h))
    im.putdata([tuple(round(i+(j-i)*y/h) for i,j in zip(a,b)) for y in range(h)])
    return im.resize((w,h))
bg=gradient(1280,720,(250,248,255),(229,219,248))
d=ImageDraw.Draw(bg)
oval(1160,54,240,234,'#eee7fc')
oval(280,710,600,172,'#dfd2f1')
for i in range(25): oval(39+i%5*16,138+i//5*16,2,2,'#bda5df')
sky=gradient(820,360,(26,23,63),(99,64,139))
def host(side,x,y,w,t,mood,level=0,accent=0):
    blink=round(t*fps)%(53 if side=='O' else 47)==(32 if side=='O' else 16)
    if side=='Z':y+=6*sin(t*3)
    y-=3*min(1,level)+accent*6
    im=sprite(side,mood,level,blink,xy(w,w))
    frame.paste(im,xy(x-w/2,y-w/2),im)
    if accent and mood in 'SQ':
        mark='!' if mood=='S' else '?'
        label(x+w*(.25 if side=='O' else -.26),y-w*.34-accent*6,mark,round(w*.15),plum)

def subscribe(t):
    global frame,d
    frame=bg.copy()
    d=ImageDraw.Draw(frame)
    for x,y,r in [(145,147,12),(324,186,7),(997,165,14),(1125,106,7),
                  (443,326,11),(848,396,9),(171,538,8),(1105,548,12)]:
        a=r*(1+.25*sin(t*3+x))
        poly([(x,y-a*1.6),(x+a*.3,y-a*.3),(x+a,y),(x+a*.3,y+a*.3),
              (x,y+a*1.6),(x-a*.3,y+a*.3),(x-a,y),(x-a*.3,y-a*.3)],plum if r>10 else '#ea77ae')
    label(640,92,'Learn With Obscure',62,ink)
    label(640,162,'What should we explore next?',26,plum)
    for side,x in [('O',280),('Z',1000)]:
        oval(x,506,102,9,'#cebfe7')
        host(side,x,352,382,t,'W' if (side=='Z' and .6<t<1.35) else 'J')
    # Centre the YouTube Studio channel element over this medallion.
    for r,c in [(129,'#dcd0f5'),(120,white),(110,plum),(102,ink)]:
        oval(640,351,r,r,c)
    for i in range(3):
        a=t*.6+i*2*pi/3
        oval(640+125*cos(a),351+125*sin(a),6,6,[pink,aqua,gold][i])
    label(640,348,'</>',68,white)
    y=559+10*(1-ease(t*2))
    box(468,y+6,344,82,'#522983',41)
    box(468,y,344,82,plum,41)
    poly([(509,y+28),(509,y+54),(531,y+41)],white)
    label(661,y+41,'SUBSCRIBE',34)
    return frame

@lru_cache(None)
def wrap(s,width,sz):
    rows=['']
    for word in s.split():
        test=(rows[-1]+' '+word).strip()
        if font(sz).getlength(test)>px(width): rows.append(word)
        else: rows[-1]=test
    return rows
from illustrations import paint as illustrate

def art(k,t,j,u,p):
    tools=dict(box=box,oval=oval,poly=poly,line=line,label=label)
    if k not in ('plans','hall'):
        illustrate(k,t,j,u,p,**tools)
    elif k=='plans':
        for i in range(0,821,25): line([(i,0),(i,360)],'#4a447a',1)
        for i in range(0,361,25): line([(0,i),(820,i)],'#4a447a',1)
        label(410,54,'SAN FRANCISCO    /    7 POOLS',22,gold)
        box(127,95,566,206,white)
        box(131,99,558,198,night)
        for n in range(7):
            x=147+n*76
            y=121
            box(x,y,68*ease(t*1.4-n*.25),154,'#297e97',5)
            if t*1.4-n*.25>=1:
                for a in range(3):line([(x+16+a*18,y+9),(x+16+a*18,y+145)],aqua,1)
        for x in range(139,680,49):
            for y in [95,297]:box(x-4,y-2,8,8,gold)
        for x in (108,712):
            line([(x,95),(x,301)],aqua,1)
            for y in [95,301]:line([(x-6,y),(x+6,y)],aqua,1)
        if j==3:
            for n in range(3):
                x=201+147*n
                box(x,310,128,34,night,12)
                label(x+64,327,['PLANS','PHOTOS','MODEL'][n],15,gold)
                if n<2:line([(x+128,327),(x+147,327)],aqua,2)
        if j==1:
            box(214,157,392,72,ink,13)
            label(410,193,'1966   /   Fire',33,gold)
    elif k=='hall':
        from sutro import bath_hall
        bath_hall(t,j,u,p,box=box,oval=oval,poly=poly,line=line,label=label)
    if k in ('court','sound','path'):
        side=k=='path' and j==0
        top=k=='path' and j>0
        # In overhead coordinates the baseline spans 720..724. The
        # contact mark spans 723..731. One unit overlaps the paint.
        edge,paint,mark,radius=724,4,727,4
        def ball(a):
            x=99+(mark-99)*a
            y=115+145*a
            height=(1-a)*(80+320*a)
            if top:return x,y
            if side:return x,262-height
            # Project the very same contact into the end-on view.
            depth=(x-96)/(edge-96)
            scale=1/(1+1.6*depth)
            return 410+(y-180)*2.86*scale,330-276*depth*2.6*scale-height*scale
        if side:
            # The playing surface ends at the painted baseline in all views.
            box(96,270,edge-96,14,'#206572')
            for q in range(12):box(96+q*52,270,25,14,'#297d80')
            box(96,270,paint,14,white)
            box(edge-paint,270,paint,14,white)
            line([(edge-2,286),(edge-2,302)],white,2)
            label(edge-2,321,'BASELINE',17)
            if t>0:
                label(410,305,'NET',16,aqua)
            box(406,193,8,77,aqua)
            label(410,40,'SIDE VIEW',18)
        elif top:
            box(96,53,edge-96,254,'#206572')
            for q in range(10):box(97+q*62.6,55,31,250,'#25757b')
            line([(edge,53),(96,53),(96,307),(edge,307)],white,4)
            box(edge-paint,53,paint,254,white)
            line([(410,53),(410,307)],white,5)
            for x in (241,579):line([(x,53),(x,307)],white,2)
            line([(241,180),(579,180)],white,2)
            label(410,25,'OVERHEAD REPLAY',18)
        else:
            court=[(269,54),(551,54),(777,330),(43,330)]
            poly(court,'#206572')
            for q in range(8):
                a=q/8
                b=a+.0625
                poly([(269+282*a,54),(269+282*b,54),(43+734*b,330),(43+734*a,330)],'#266f7b')
            line(court+[court[0]],white,4)
            for y in (79,190):
                w=141+(y-54)*226/276
                line([(410-w,y),(410+w,y)],white,2)
            line([(410,79),(410,190)],white,2)
            for x in range(170,652,10):line([(x,103),(x,131)],aqua,1)
            for h in range(107,132,5):line([(160,h),(660,h)],'#98b6cd',.7)
            line([(160,103),(660,103)],white,4)
            line([(160,103),(160,132)],white,5)
            line([(660,103),(660,132)],white,5)
        if top:
            a=1 if j>=2 else min(1,max(0,u)*1.85)
        elif side:
            a=min(1,max(0,u)*1.65)
        else:
            a=min(1,(t%2.25)/1.83)
        line([ball(n*a/60) for n in range(61)],gold,3)
        x,y=ball(a)
        if k=='court' and a<.985:
            depth=(3+628*a)/628
            ground=330-276*depth*2.6/(1+1.6*depth)
            oval(x,ground,9-5*a,3-1.5*a,'#143b54')
        r=radius if top and a==1 else 8 if top or side else 11-7*a
        oval(x,y,r,r,'#ff9253' if top and a==1 else '#eafa69')
        if a<1 or side:
            oval(x-r*.28,y-r*.37,r*.23,r*.20,white)
        if side and a==1:
            # The full ball is wider than its contact patch.
            box(mark-radius,268,2*radius,3,'#ff9253')
        if top and a==1:
            d.ellipse(rect(x-18,y-18,36,36),outline=gold,width=px(3))
            if j>=2:
                # Magnify the contact area, not the ball's silhouette.
                zoom=12
                cx,cy=340,181
                line([(x-18,y),(495,221)],gold,2)
                box(127,60,370,237,night,18)
                label(312,86,'CONTACT MARK    /    12×',17)
                box(154,109,cx-154,144,'#206572')
                box(cx-paint*zoom,109,paint*zoom,144,white)
                oval(cx+(mark-edge)*zoom,cy,radius*zoom,radius*zoom,'#ff9253')
                label(218,181,'COURT',16)
                label(312,275,'IN   •   TOUCHES THE LINE',18,aqua)
        if k=='sound':
            box(0,238,820,122,night)
            for i in range(130):
                h=3+abs(sin(i*13))*45*np.exp(-((i-65)%33)/6)
                line([(20+i*6,300-h),(20+i*6,300+h)],aqua,3)
            x=20+6*((t*28)%130)
            line([(x,247),(x,353)],pink,4)
def render(index,fr):
    global frame,d
    if fr>=card_start:return subscribe((fr-card_start)/fps)
    k,title,source,start,lines=scenes[index]
    stop=scenes[index+1][3] if index+1<len(scenes) else card_start
    t=(fr-start)/fps
    j=max([i for i,l in enumerate(lines) if l[0]<=fr] or [0])
    at,dur,who,s,clip=lines[j]
    u=(fr-at)/dur
    level=jaws[at][fr-at] if 0<=u<1 else 0
    frame=bg.copy()
    d=ImageDraw.Draw(frame)
    stage=k in ('hook','outro','bye')
    if stage:
        # Small drifting glints frame the hosts without obscuring the captions.
        for n in range(17):
            x=48+((n*223)%1185)
            y=115+n*161%386+8*sin(t+n)
            if 190<x<569 or 706<x<1109 or y<142:continue
            r=4+2*sin(t*2+n)
            poly([(x,y-r*1.6),(x+r*.32,y-r*.3),(x+r,y),(x+r*.32,y+r*.3),
                  (x,y+r*1.6),(x-r*.32,y+r*.3),(x-r,y),(x-r*.32,y-r*.3)],'#b8a2dc')
        label(58,43,'LEARN WITH OBSCURE',18,'#795e99','lm')
        if k=='hook':
            label(640,105,title,46,plum)
        else:
            label(640,104,title,42,plum)
        xs=[360,920]
        y=356
        w=406
    else:
        label(640,55,title,43,ink)
        label(640,100,source,19,plum)
        panel=sky.copy()
        d=ImageDraw.Draw(panel)
        art(k,t,j,u,(fr-start)/(stop-start))
        d=ImageDraw.Draw(frame)
        box(230,141,820,360,'#ccbee5',24)
        frame.paste(panel,xy(230,131),mask)
        label(640,523,'LEARN WITH OBSCURE     /     ILLUSTRATION',15,'#796394')
        xs=[109,1167]
        y=392
        w=248
    for side,x,mood in zip('OZ',xs,moods(k,j)):
        accent=sin(pi*(fr-at)/10) if at<fr<at+10 else 0
        oval(x,y+w*.4,w*.27,w*.026,'#cabce0')
        host(side,x,y,w,fr/fps,mood,level if who==side else 0,accent)
        if k=='hook' and j<2:
            label(x,146,'Obscure  /  Host' if side=='O' else 'Zeno Sensei  /  AI co-host',17,ink)
    box(82,565,1116,125,white,28)
    x=189 if who=='O' else 1091
    box(x-85,546,170,40,plum if who=='Z' else ink,20)
    label(x,566,'Zeno Sensei' if who=='Z' else 'Obscure',19)
    for size in range(29,17,-1):
        rows=wrap(s,1040,size)
        if len(rows)<=3:break
    for i,r in enumerate(rows):
        label(640,633+(i-(len(rows)-1)/2)*(size+4),r,size,ink)
    box(0,714,1280*(fr-start)/(stop-start),6,plum)
    return frame
mask=Image.new('L',sky.size)
ImageDraw.Draw(mask).rounded_rectangle((0,0,sky.width-1,sky.height-1),px(24),255)
if args.check:
    render(len(scenes)-1,card_start+fps).resize((480,270)).save(work/"subscribe.jpg")
    for i,(*_,lines) in enumerate(scenes):
        for j,(at,*_) in enumerate(lines):
            im=render(i,at+4)
            assert im.size == (WIDTH,HEIGHT)
            if j==min(3,len(lines)-1):im.resize((480,270)).save(work/f'{i:02}.jpg',quality=93)
    sys.exit()
if not opening.exists():
    sp.run([sys.executable,'build.py','--height',str(HEIGHT)],check=True)
out=Path('Astra_Showcase_Final.mp4' if final else 'Astra_Showcase_v6.mp4')
if not final and HEIGHT!=720:
    out=Path(f'Astra_Showcase_v6_{HEIGHT}p.mp4')
temp=out.with_suffix('.partial.mp4')
command=ff('-f','rawvideo','-pix_fmt','rgb24','-s',size,'-r',fps,'-i','-', '-i',opening,'-i',work/'voice.wav',
    '-filter_complex','[0:v]fps=24,format=yuv420p[v];[1:v][1:a][v][2:a]concat=n=2:v=1:a=1[video][audio]',
    '-map','[video]','-map','[audio]','-c:v','libx264','-threads','5','-preset','veryfast','-crf','18','-c:a','aac','-b:a','160k','-movflags','+faststart',temp)
with sp.Popen(command,stdin=sp.PIPE) as proc:
    for index,(key,_,_,start,_) in enumerate(scenes):
        print('Rendering',key,flush=True)
        stop=scenes[index+1][3] if index+1<len(scenes) else f
        for fr in range(start,stop):
            proc.stdin.write(render(index,fr).tobytes())
    proc.stdin.close()
    if proc.wait():raise RuntimeError('FFmpeg render failed')

temp.replace(out)
print(f'Saved {out.resolve()} ({size})')
