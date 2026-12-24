"""Illustrative perspective study of the bath hall. Units are scenic, not surveyed."""
from math import cos, sin, pi

def bath_hall(t, cue, fraction, progress, *, box, oval, poly, line, label):
    def ease(v):
        v=max(0,min(1,v))
        return v*v*(3-2*v)

    paper='#fff1ca'
    brass='#edb869'
    iron='#173745'
    aqua='#7be4e3'
    navy='#132940'
    if cue==0:
        box(0,0,820,360,navy)
        for x in range(0,820,20):
            line([(x,0),(x,360)],'#243d55',1)
        for y in range(0,360,20):
            line([(0,y),(820,y)],'#243d55',1)
        label(410,36,'FLOOR PLAN    /    SCHEMATIC',17,aqua)
        # Retain the preceding diagram's seven pools, with a dimension study.
        box(127,95,566,206,paper)
        box(131,99,558,198,navy)
        for n in range(7):
            x=147+n*76
            y=121
            box(x,y,68,154,aqua,3)
            box(x+2,y+2,64,150,'#236079',2)
            for m in range(3):
                line([(x+16+m*18,y+9),(x+16+m*18,y+145)],'#438196',1)
            oval(x+34,y+77,16,16,navy)
            label(x+34,y+77,str(n+1),17,paper)
        for i in range(12):
            x=139+i*49
            for y in [95,297]:
                box(x-4,y-2,8,8,brass)
        for x in [127,693]:
            line([(x,62),(x,88)],aqua,1)
            line([(x-5,79),(x+5,69)],aqua,2)
        line([(119,74),(701,74)],aqua,1)
        line([(106,95),(106,301)],aqua,1)
        for y in [95,301]:
            line([(97,y),(119,y)],aqua,1)
        a=136+546*ease(fraction*1.6)
        line([(a,101),(a,294)],brass,2)
        label(410,331,'ROOF HEIGHT   ?' if fraction>.58 else 'WALLS   +   POOLS',18,brass)
        return

    # Slow camera move along the central aisle. All views share a pinhole projection.
    move=ease((progress-.21)/.79)
    eye=4.25-.62*move
    shift=-.7+1.45*move
    z0=2.15*move
    horizon=196+14*move
    focal=350
    def project(x,y,z):
        k=focal/(z-z0)
        return 410+(x-shift)*k,horizon+(eye-y)*k
    def face(vertices,c):
        poly([project(*v) for v in vertices],c)
    def beam(a,b,c,width=.07):
        line([project(*a),project(*b)],c,max(.55,width*focal/((a[2]+b[2])*.5-z0)))
    def deck(x1,x2,z1,z2,y,c):
        face([(x1,y,z1),(x2,y,z1),(x2,y,z2),(x1,y,z2)],c)
    def post(x,z,y1,y2,c,w):
        beam((x,y1,z),(x,y2,z),c,w)
    def roof(x):
        return 10.7-abs(x)*.36

    box(0,0,820,360,'#ffe9b8')
    # Sunlit end wall and fanlight.
    far=59
    face([(-13,0,far),(13,0,far),(13,7,far),(0,11,far),(-13,7,far)],'#eab67f')
    for x in range(-10,11,2):
        beam((x,0,far),(x,7,far),'#f9d49a',.15)
        for y in [1,4]:
            face([(x-.65,y,far),(x+.65,y,far),(x+.65,y+1.95,far),(x-.65,y+1.95,far)],'#427580')
    cx,cy=project(0,7.2,far)
    oval(cx,cy,15,15,iron)
    oval(cx,cy,13,13,'#fff3cb')
    for a in range(8):
        line([(cx,cy),(cx+13*cos(a*pi/4),cy+13*sin(a*pi/4))],iron,1)

    # Repeated glazing bars meet at the ridge. Keep all ribs in perspective.
    for side in (-1,1):
        face([(0,10.7,4),(side*13,roof(13),4),(side*13,roof(13),far),(0,10.7,far)],'#b1dee0')
        for m in range(13):
            x=side*m
            nx=x+side
            face([(x,roof(x),4),(nx,roof(nx),4),(nx,roof(nx),far),(x,roof(x),far)],
                 (['#c4e6e1','#d9f0e4','#fff1c9','#c2e0dc'] if side<0 else
                  ['#9bc9ce','#bae1dc','#cfe3cd','#9fc6c6'])[m%4])
            beam((x,roof(x),4),(x,roof(x),far),'#507178',.025)
        for z in range(5,60,2):
            beam((0,10.7,z),(13*side,roof(13),z),'#749093',.047)
        x=side*13
        face([(x,0,4),(x,6.1,4),(x,6.1,far),(x,0,far)],'#cf9168')
        for z in range(57,5,-3):
            face([(x,1,z),(x,5.6,z),(x,5.6,z+2.5),(x,1,z+2.5)],'#ffedba' if side<0 else '#9ebfb9')
            beam((x,4,z),(x,4,z+2.5),iron,.08)

    # Tiled walkways, seven basins and moving highlights.
    deck(-13,13,4,far,0,'#e7b075')
    for i in range(-12,13):
        beam((i,0,5),(i,0,far),'#a97559',.018)
    for z in range(6,59):
        beam((-13,0,z),(13,0,z),'#b78460',.022)
    for n in range(7):
        z=5+7.5*n
        deck(-7.8,7.8,z,z+7,0,paper)
        deck(-7.57,7.57,z+.16,z+6.84,0,'#154455')
        for q in range(15):
            v=z+.4+q*.42
            deck(-7.46,7.46,v,v+.43,0,['#167386','#1d8491','#208d96','#258f99','#31a3a6'][min(4,q//3)])
        for i in range(90):
            v=z+.55+(i*1.376)%6
            x=6.95*sin(i*2.436+n)+.16*sin(t*1.8+i)
            w=.1+.36*(1+sin(t*3+i))*.5
            beam((x-w,0,v),(x+w,0,v),['#58c1bb','#97ded0','#106778','#56b3b4'][i%4],.035)
        for side in (-1,1):
            for h in range(13):
                v=z+.53+.47*h
                x=side*(6.9+.16*sin(t*2+h))
                beam((x-.32,0,v),(x+.32,0,v),'#135867',.11)
    for side in (-1,1):
        x=side*8
        for z in range(9,59,2):
            post(x,z,0,.9,iron,.065)
        for h in [.43,.9]:
            beam((x,h,6),(x,h,far),iron,.055)
        deck(side*10,side*13,5,far,3.2,'#88624d')
        for y,c,w in [(3.21,iron,.32),(3.36,brass,.09),(4.3,iron,.09)]:
            beam((side*10,y,5),(side*10,y,far),c,w)
        for z in range(8,59):
            post(side*10,z,3.25,4.3,iron,.06)
    # Open-web trusses with diagonal braces, capitals and suspended lamps.
    for z in range(57,8,-6):
        for side in (-1,1):
            x=9*side
            post(x,z,0,roof(x),iron,.29)
            post(x-.08,z,.3,7.18,'#537577',.065)
            for y,w,c in [(0,.62,iron),(.46,.46,brass),(5.96,.54,brass),(6.1,.64,iron)]:
                beam((x-w/2,y,z),(x+w/2,y,z),c,.17)
            beam((x,4.85,z),(side*7.25,6.44,z),iron,.17)
            beam((x,5.15,z),(side*10.8,6.25,z),iron,.13)
            beam((0,10.7,z),(side*13,roof(13),z),iron,.22)
            beam((0,8.65,z),(x,6.14,z),iron,.16)
            for m in range(6):
                a=m*1.5
                b=a+1.5
                low=lambda v:8.65-v*2.51/9
                beam((side*a,roof(a),z),(side*a,low(a),z),iron,.089)
                beam((side*a,low(a),z),(side*b,roof(b),z),iron,.083)
            post(6.3*side,z,5.42,6.99,iron,.04)
            lx,ly=project(6.3*side,5.42,z)
            r=78/(z-z0)
            oval(lx,ly,r,r,paper)
            oval(lx,ly-r*.7,1.38*r,.53*r,iron)
        if z==15 and cue==2:
            amount=ease(fraction*2.4)
            for side in (-1,1):
                x=9*side
                post(x,z,0,roof(x)*min(1,amount*2),brass,.135)
                if amount>.5:
                    end=x*(2-2*amount)
                    beam((x,roof(x),z),(end,roof(end),z),'#ff963c',.19)
            if amount>.97:
                x,y=project(0,10.7,z)
                oval(x,y,5,5,'#ff963c')
                oval(x,y,2,2,paper)
    if cue==3:
        # An invented blind spot illustrates the uncertainty discussed by the hosts.
        x,y=project(9,3,15)
        for a in range(0,360,18):
            line([(x+40*cos(i*pi/180),y+40*sin(i*pi/180)) for i in (a,a+11)],paper,3)
        oval(x,y,22,22,navy)
        label(x,y,'?',26,paper)
    caption=['','INTERIOR STUDY','ROOF SUPPORTS','UNSEEN DETAIL','ILLUSTRATIVE MODEL'][cue]
    box(283,302,254,39,navy,17)
    label(410,321,caption,16,paper)
