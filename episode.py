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
        dur=ceil(len(clip)/N)
        lines.append((f,dur,who,line,clip))
        f+=dur+4
f+=18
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
sheet=Image.open('reveal/pose5.webp').convert('RGBA')
obs=[sheet.crop((512*(i%3),512*(i//3),512*(i%3+1),512*(i//3+1))) for i in range(9)]
zen=[Image.open('turn/zeno_%04d.png'%i).convert('RGBA') for i in [55,64,70,76,80,84]]
@lru_cache(180)
def sprite(side,i,w):
    return (obs if side=='O' else zen)[i].resize(xy(w,w),Image.Resampling.LANCZOS)
def host(side,x,y,w,t,speaking):
    if side=='O':
        i=[8,0,2,1,3,4,6,2][int(t*9)%8] if speaking else 8
    else:
        i=round(2.5+2.5*sin(t*(2 if speaking else .7)))
        y+=7*sin(t*3)
    im=sprite(side,i,w)
    frame.paste(im,xy(x-w/2,y-w/2),im)
@lru_cache(None)
def wrap(s,width,sz):
    rows=['']
    for word in s.split():
        test=(rows[-1]+' '+word).strip()
        if font(sz).getlength(test)>px(width): rows.append(word)
        else: rows[-1]=test
    return rows
def city(t):
    for i in range(17):
        x=(54*i-t*28)%918-60
        h=70+87*(1+sin(17*i))
        box(x,270-h,50,h,'#302454')
        for j in range(int(h/23)):
            for k in range(3):
                if (j*k+i+j)%3: box(x+6+14*k,278-h+22*j,7,11,[pink,gold,aqua][i%3])
    box(0,269,820,91,night)
    for i in range(10):
        x=(100*i-t*200)%1000-80
        box(x,313,59,4,muted)
        line([(x,326),(x-20,360)],'#533976',6)
    for i in range(92):
        x=(29*i-t*98)%820
        y=(17*i+380*t)%360
        line([(x,y),(x-6,y+16)],'#918dc9',1)
def temple(x,y):
    for i in range(5): box(x-120+56*i,y-104,16,108,'#513258')
    for i in range(3):
        w=151-i*25
        v=y-102-32*i
        poly([(x-w,v-12),(x-w+22,v-9),(x,v-51),(x+w-22,v-9),(x+w,v-12),(x+w-22,v+6),(x-w+22,v+6)],night)
        line([(x-w+19,v+4),(x+w-19,v+4)],gold,4)
    box(x-154,y,308,11,night)
def art(k,t,j,u,p):
    if k in ('rain','ramen'):
        city(t)
        if k=='ramen':
            x=120+470*(.5-.5*cos(t*.48))
            y=256+3*sin(12*t)
            poly([(x+96,y),(820,y-27),(820,y+27)],'#ae7da1')
            box(x-90,y-38,190,57,pink,17)
            poly([(x-65,y-32),(x-39,y-83),(x+30,y-83),(x+69,y-32)],pink)
            poly([(x-49,y-42),(x-31,y-74),(x+23,y-74),(x+49,y-42)],ink)
            for a in (-52,56):
                oval(x+a,y+17,22,22,night)
                oval(x+a,y+17,10,10,white)
            box(x+76,y-23,20,10,gold,4)
            box(26,24,275,73,night,16)
            label(46,45,'BROTH',16,white,'lm')
            box(46,67,235,11,ink,5)
            box(46,67,230 if j<2 else 123 if j<5 else 206,11,aqua if j<2 or j>=5 else pink,5)
            for i in range(4):
                xx=(t*55+116*i)%1320-135
                box(xx,120,113,33,'#efe4ff',6)
                for n in range(5):box(xx+7+n*21,126,14,13,ink)
            line([(0,156),(820,156)],night,6)
        else:
            for i in range(55):
                x=13+i*493%790
                y=(i*139+t*(i%6+2))%365
                oval(x,y,4,6,'#b5b9ea')
            for i in range(25): box(32+30*i,316,15,5,white)
            for i,c in enumerate([aqua,pink]):
                x=292+240*i
                y=55+260*min(1,p*1.52)+sin(t*2+i*pi)*min(20,260*max(0,.66-p))
                line([(x,0),(x,y)],'#bcb8ef',5)
                poly([(x,y-55),(x-24,y),(x+24,y)],c)
                oval(x,y,25,28,c)
                oval(x-9,y-7,6,9,white)
                label(x+51,y,'AB'[i],26)
    elif k=='bridge':
        for i in range(6):
            x=i*165
            poly([(x-180,300),(x,88+45*sin(i*5)),(x+180,300)],'#55427c')
        box(0,280,820,90,'#226184')
        for i in range(35):
            x=(i*79+t*45)%875-46
            line([(x,282+i*29%76),(x+32,282+i*29%76)],aqua,2)
        for x in (0,665):
            box(x,204,155,156,night)
            box(x,196,155,12,muted)
        if j>=3:
            for i in range(6):
                x=155+85*i
                if j==3 and u*9<i:break
                line([(x,201),(x+42,123),(x+85,201),(x,201)],gold,7)
                if i:line([(x-43,123),(x+42,123)],pink,6)
        if j>=5:
            x=82+658*ease((p-.69)/.30)
            box(x-70,139,143,50,gold,9)
            box(x+60,164,23,25,gold,4)
            for i in range(5):box(x-61+i*26,145,21,19,ink,3)
            for a in (-44,48):
                oval(x+a,187,12,12,night)
                oval(x+a,187,6,6,white)
        label(410,44,'MIND THE GAP' if j<3 else 'BUDGET   /   LIMITED' if j<5 else 'LOAD TEST',21,gold)
    elif k=='label':
        # Move the entire shelf past the camera, then replay the same label slowly.
        x=985-1150*ease((u-.66)*3) if j==0 else -165 if j<3 else 985-575*ease(u) if j==3 else 410
        box(0,294,820,66,ink)
        for i in range(-3,5):
            a=x+i*284
            c=gold if i==0 else '#8368ae'
            box(a-87,79,174,211,c,24)
            oval(a,287,79,11,'#36264d')
            oval(a,81,79,12,white)
            oval(a,80,68,7,muted)
            oval(a+31,80,17,5,ink)
            box(a-87,135,174,90,night,3)
            if not i:
                label(a,163,"LEFTY'S",28,aqua)
                label(a,199,'LEMONADE',21,gold)
            else:label(a,181,'•  •  •',28,muted)
        label(410,328,'REPLAY    /    OUR EXAMPLE' if j>=3 else 'WATCH CLOSELY',18)
    elif k in ('drawing','inspect'):
        for x in range(0,821,26):line([(x,0),(x,360)],'#473979',1)
        for y in range(0,361,26):line([(0,y),(820,y)],'#473979',1)
        if k=='drawing' and j<3:
            # Project the same drilled plate as its orientation changes.
            a=.65+.45*sin(t*1.1)
            def project(x,y,z=0):
                r=x*cos(a)+z*sin(a)
                depth=x*sin(a)-z*cos(a)
                return (410+r,170+y*.94-depth*.34)
            for z,c in [(38,muted),(0,aqua)]:
                face=[project(x,y,z) for x,y in [(-180,-88),(180,-88),(180,88),(-180,88)]]
                if z==0:
                    for i in (1,2):poly([back[i],back[(i+1)%4],face[(i+1)%4],face[i]],'#33849c')
                poly(face,c)
                back=face
            for h in (-95,95):
                poly([project(h+26*cos(i*pi/32),26*sin(i*pi/32)) for i in range(64)],night)
            label(410,326,'3D MODEL',18)
        elif k=='inspect' and j>=3:
            box(168,51,484,253,night,23)
            for i in range(3):
                x=265+145*i
                box(x-57,112,114,75,[aqua,gold,pink][i],7)
                for dx in (-28,28):oval(x+dx,148,10,10,ink)
                label(x,216,'0'+str(i+1),18)
            box(207,259,406,5,muted)
            box(207,259,406*((t*.18)%1),5,aqua)
            label(410,78,'VIDEO WALKTHROUGH',18)
            label(410,332,'Illustrative sequence',16)
        else:
            for x,w in [(272,340),(660,38)]:
                box(x-w/2,83,w,176,aqua)
                box(x-w/2+4,87,w-8,168,night)
            for x in (183,361):
                oval(x,171,26,26,aqua)
                oval(x,171,22,22,night)
                line([(x-46,171),(x+46,171)],muted,2)
                line([(x,128),(x,214)],muted,2)
            for y in (145,197):
                for x in range(641,677,10):line([(x,y),(x+5,y)],white,2)
            label(272,296,'FRONT',20)
            label(660,296,'SIDE',20)
            if k=='inspect':
                x=80+(t*125)%640
                line([(x,57),(x,274)],gold,4)
    elif k=='finish':
        city(t)
        for i in range(24):
            for n in range(2):box(26+32*i,265+16*n,32,16,white if (n+i)%2 else ink)
        for i,c in enumerate([aqua,pink,gold]):
            x=185+225*i
            y=62+[168,144,215][i]*ease((u-.12*i)*1.8) if j==0 else [230,206,277][i]
            r=27 if i!=2 or j<1 else 27+32*(ease(u*2) if j==1 else 1)
            if i==2 and j>=1:y-=60*(ease(u*2) if j==1 else 1)
            line([(x,0),(x,y)],muted,4)
            poly([(x,y-2*r),(x-r,y),(x+r,y)],c)
            oval(x,y,r,r,c)
            oval(x-r*.36,y-r*.3,r*.18,r*.27,white)
            if i==2 and j>=2:
                for n in range(4):
                    oval(x+18*cos(n*3),y+18*sin(n*4),7,4,'#448c53')
        label(410,330,'PHOTO FINISH' if j<2 else 'WINNER    /    RAMEN BROTH',22,gold)
    elif k=='plans':
        for i in range(0,821,25): line([(i,0),(i,360)],'#4a447a',1)
        for i in range(0,361,25): line([(0,i),(820,i)],'#4a447a',1)
        label(410,54,'SAN FRANCISCO    /    7 POOLS',22,gold)
        box(127,95,566,206,white)
        box(131,99,558,198,night)
        for n in range(7):
            x=151+n%4*133+(66 if n>=4 else 0)
            y=118+n//4*87
            box(x,y,115*ease(t*1.4-n*.25),68,'#297e97',5)
            for a in range(3):line([(x+9,y+16+a*18),(x+106,y+16+a*18)],aqua,1)
        if j==1:
            box(214,157,392,72,ink,13)
            label(410,193,'1966   /   Fire',33,gold)
    elif k=='hall':
        for i in reversed(range(8)):
            scale=1/(1+.32*(i+1-(t*.32)%1))
            w=470*scale
            h=210*scale
            x=410-w
            y=180+h*.94
            c=muted if i>2 else white
            line([(x,y),(x,180-h*.55),(410,180-h),(410+w,180-h*.55),(410+w,y)],c,4)
            line([(x,180-h*.55),(410+w,180-h*.55)],c,2)
        poly([(30,360),(342,211),(478,211),(790,360)],'#31869f')
        for a in range(24):
            y=211+(a*7+t*16)%150
            x=410+sin(a*9)*(y-175)*1.55
            line([(x-24,y),(x+24,y)],aqua,2)
        label(410,321,['PLAN','INTERIOR PHOTO','ROOFLINE','MISSING DATA','ESTIMATE'][j],20,white)
    elif k=='sun':
        x=90+640*(.5-.5*cos(t*.35))
        oval(x,120-80*sin(x/820*pi),46,46,gold)
        for a in range(5):
            poly([(a*220-220,293),(a*220,76+61*cos(a*4)),(a*220+220,293)],'#79569b')
        box(0,273,820,87,'#f2eaff')
        poly([(274,278),(537,278),(537+(410-x),360),(274+(410-x),360)],muted)
        temple(410,270)
    elif k in ('court','sound','path'):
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
            line([(edge,53),(96,53),(96,307),(edge,307)],white,4)
            box(edge-paint,53,paint,254,white)
            line([(410,53),(410,307)],white,5)
            for x in (241,579):line([(x,53),(x,307)],white,2)
            line([(241,180),(579,180)],white,2)
            label(410,25,'OVERHEAD REPLAY',18)
        else:
            court=[(269,54),(551,54),(777,330),(43,330)]
            poly(court,'#206572')
            line(court+[court[0]],white,4)
            for y in (79,190):
                w=141+(y-54)*226/276
                line([(410-w,y),(410+w,y)],white,2)
            line([(410,79),(410,190)],white,2)
            for x in range(170,652,10):line([(x,103),(x,131)],aqua,1)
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
        r=radius if top and a==1 else 8 if top or side else 11-7*a
        oval(x,y,r,r,'#ff9253' if top and a==1 else '#eafa69')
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
    elif k in ('shader','metal','test'):
        for i in range(2):
            x=35+i*389
            label(x+182,37,(['REFERENCE','METAL'] if k=='metal' else ['REFERENCE','PORT'] if k=='test' else ['STILL WATER','RIPPLES'])[i],18)
            box(x,70,362,227,'#694697',14)
            dx=66*sin(t*.65) if k!='test' or j>=1 else 0
            bad=i and ((k=='metal' and j in (2,3)) or (k=='test' and 1<=j<=2))
            for a in range(3):
                xx=x+95+83*a+dx*.7
                h=48+21*a
                c=[pink,gold,aqua][a]
                box(xx-28,187-h,56,h,c,4)
                for y in range(0,h,3):
                    z=xx if k=='shader' and i==0 else xx+9*sin(y*.29+t*4)+4*cos(y+t*7)
                    if bad:z=2*(x+181)-z
                    line([(z-25,191+y),(z+25,191+y)],c,2)
            line([(x,187),(x+362,187)],white)
        if k=='test': msg='CAMERA B   /   MISMATCH' if bad else 'BOTH ANGLES PASS' if j>=3 else 'CAMERA A   /   PASS'
        elif k=='metal':msg='CHECK THE COLORS' if bad else 'DirectX  +  Vulkan     →     Metal'
        else:msg='SHADER    /    PIXEL COLOR'
        label(410,329,msg,22,pink if bad else aqua)
    elif k=='chip':
        for i in range(10):
            y=85+i*21
            for sign in (-1,1):
                x=410+sign*134
                pts=[(x,y),(x+sign*55,y),(x+sign*117,y+(i-5)*11),(x+sign*296,y+(i-5)*11)]
                line(pts,muted,3)
                oval(*pts[-1],6,6,aqua)
                oval(x+sign*((t*124+29*i)%290),y+(i-5)*11*min(1,max(0,((t*124+29*i)%290-55)/62)),4,4,gold)
        box(270,44,280,272,ink,25)
        box(282,56,256,248,'#544185',22)
        label(410,180,'AMD' if j<2 else 'Which chip?',34)
    elif k=='loop':
        for i,word in enumerate(['Build','Run','Compare','Revise']):
            a=i*pi/2-pi/2
            x=410+234*cos(a)
            y=180+117*sin(a)
            box(x-84,y-29,168,58,plum,20)
            label(x,y,word,23)
            for n in range(1,12):
                b=a+pi*n/24
                if abs(sin(b))<.88 and abs(cos(b))<.93:oval(410+234*cos(b),180+117*sin(b),4,4,muted)
        a=t*1.4-pi/2
        oval(410+234*cos(a),180+117*sin(a),10,10,gold)
        label(410,180,'ONE TASK',20,aqua)
    elif k=='score':
        for i,(name,val,c) in enumerate([('Max effort',60.8,muted),('Persistent mode',76.5,aqua)]):
            y=66+110*i
            label(65,y,name,23,white,'lm')
            box(65,y+26,570,28,ink,10)
            amount=ease((t-lines_score-i*3)*1.4)
            if amount:
                box(65,y+26,5.7*val*amount,28,c,10)
                label(750,y+40,f'{val}%',28,c,'rm')
        label(410,300,'+15.7 percentage points' if j>=3 else 'KernelGen 1P',26,gold)
    elif k=='access':
        for i,name in enumerate(['ChatGPT','Codex','API']):
            x=166+i*244
            c=[aqua,pink,gold][i]
            oval(x,143,78,78,ink)
            label(x,143,['...','>_','{ }'][i],46,c)
            label(x,256,name,26)
        if j>0:label(410,320,'Try a task you can verify.',21,aqua)

def render(index,fr):
    global frame,d,lines_score
    k,title,source,start,lines=scenes[index]
    stop=scenes[index+1][3] if index+1<len(scenes) else f
    t=(fr-start)/fps
    j=max([i for i,l in enumerate(lines) if l[0]<=fr] or [0])
    at,dur,who,s,clip=lines[j]
    u=(fr-at)/dur
    speaking=0<=u<1 and abs(clip[(fr-at)*N:(fr-at+1)*N]).max()>.06
    frame=bg.copy()
    d=ImageDraw.Draw(frame)
    stage=k in ('hook','outro','bye')
    if stage:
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
        if k=='score':lines_score=(lines[2][0]-start)/fps
        art(k,t,j,u,(fr-start)/(stop-start))
        d=ImageDraw.Draw(frame)
        box(230,141,820,360,'#ccbee5',24)
        frame.paste(panel,xy(230,131),mask)
        label(640,523,'LEARN WITH OBSCURE     /     ILLUSTRATION',15,'#796394')
        xs=[109,1167]
        y=392
        w=248
    for side,x in zip('OZ',xs):
        active=who==side and speaking
        oval(x,y+w*.4,w*.27,w*.026,'#cabce0')
        host(side,x,y-(4 if active else 0),w,t,active)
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
    if fr>f-15:frame=Image.blend(frame,bg,ease((fr-f+15)/14))
    return frame
mask=Image.new('L',sky.size)
ImageDraw.Draw(mask).rounded_rectangle((0,0,sky.width-1,sky.height-1),px(24),255)
if args.check:
    for i,(*_,lines) in enumerate(scenes):
        for j,(at,*_) in enumerate(lines):
            im=render(i,at+4)
            assert im.size == (WIDTH,HEIGHT)
            if j==min(3,len(lines)-1):im.resize((480,270)).save(work/f'{i:02}.jpg',quality=93)
    sys.exit()
if not opening.exists():
    sp.run([sys.executable,'build.py','--height',str(HEIGHT)],check=True)
out=Path('Astra_Showcase_Final.mp4' if final else 'Astra_Showcase_v4.mp4')
if not final and HEIGHT!=720:
    out=Path(f'Astra_Showcase_v4_{HEIGHT}p.mp4')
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
