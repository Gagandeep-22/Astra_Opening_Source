"""Animated miniature sets for the Astra episode. Coordinates use the 820 x 360 stage."""
from math import sin,cos,pi
from functools import lru_cache

navy='#101b36'
dark='#0e1229'
cream='#fff1cf'
gold='#ffbd53'
mint='#64e8dc'
rose='#ff6494'
sky='#83b6e9'
snow='#f8f5ff'

def ease(n):
    n=min(1,max(0,n))
    return n*n*(3-2*n)

@lru_cache(256)
def mix(a,b,n):
    return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-n)+int(b[i:i+2],16)*n):02x}' for i in (1,3,5))

def paint(k,t,j,u,p,*,box,oval,poly,line,label):
    B,O,P,L,T=box,oval,poly,line,label
    def grad(x,y,w,h,a,b,n=46):
        for i in range(n):
            B(x,y+h*i/n,w,h/n+.6,mix(a,b,i/(n-1)))
    def ring(x,y,r,c,w=2,start=0,end=2*pi):
        L([(x+r*cos(start+(end-start)*i/60),y+r*sin(start+(end-start)*i/60)) for i in range(61)],c,w)
    def tag(s,x=410,y=29,w=230,c=cream):
        B(x-w/2,y-17,w,34,navy,15)
        T(x,y,s,16,c)
    def tree(x,y,h,c):
        B(x-h*.03,y-h,h*.06,h,c)
        for n in range(4):
            a=h*(.16+.036*n)
            v=y-h+h*.18*n
            P([(x,v),(x+a,v+.38*h),(x,v+.33*h),(x-a,v+.38*h)],c)
    def mountains():
        for m,c in enumerate(('#db9290','#a46883','#454469')):
            pts=[(x,110+m*50+39*sin(x*.017+m*4+t*.025)+13*sin(x*.05+m)+6*cos(x*.2)) for x in range(0,830,5)]
            P(pts+[(825,360),(0,360)],c)
        for i in range(6):
            x=(i*197+t*5)%1000-100
            y=49+27*sin(i*2)
            for off,r in ((0,15),(21,9),(-21,8)):O(x+off,y-r/2,r*1.5,r/2,'#ffddba')
    def skyline():
        grad(0,0,820,253,'#191947','#c36eb1')
        O(638,62,32,32,'#ffcfad')
        for layer in range(2):
            for i in range(22):
                x=(i*53-t*(7+layer*19))%1166-90
                y=88+layer*70+57*sin(i*17+layer*3)
                c=['#433975','#222243'][layer]
                B(x,y,52,255-y,c)
                B(x+6,y-7,21,9,c)
                L([(x+16,y),(x+16,y-23)],c,2)
                for a in range(4):
                    for b in range(min(7,int((237-y)/16))):
                        if (a+3*b+i)%5<3:
                            B(x+5+a*11,y+6+16*b,6,8,[mint,rose,gold,sky][(i+a*b)%4])
        for i in range(5):
            x=(i*216-74*t)%1080-106
            B(x,143,93,102,navy)
            B(x+4,147,85,37,[rose,'#216591'][i%2],3)
            T(x+47,165,['RAMEN','24 H'][i%2],16,cream)
            for a in range(3):B(x+9+a*27,195,20,43,gold)
            B(x-5,184,103,8,'#9c345b')
        B(0,246,820,114,'#181d3a')
        for n in range(115):
            x=(n*69-129*t)%890-40
            y=252+(n*43)%109
            L([(x,y),(x+14+10*sin(n),y)],['#54437d','#994973','#3d7894'][n%3],1.5)
    def wheel(x,y,r):
        O(x,y,r,r,dark)
        O(x,y,.65*r,.65*r,'#506381')
        for m in range(5):
            a=2*pi*m/5+t*6
            L([(x,y),(x+.55*r*cos(a),y+.55*r*sin(a))],cream,2)
        O(x,y,3,3,navy)
    def drop(x,y,r,c):
        P([(x,y-r*1.85),(x-r*.93,y-r*.22),(x+r*.93,y-r*.22)],c)
        O(x,y,r,r,c)
        O(x,y-r*.12,r*.85,r*.87,mix(c,navy,.38))
        O(x,y-r*.21,r*.81,r*.68,mix(c,navy,.63))
        ring(x,y,r*.82,cream,max(1,r*.08),.43,1.7)
        O(x-r*.36,y-r*.46,r*.18,r*.25,snow)
        O(x-r*.57,y-r*.04,r*.08,r*.08,snow)
    if k in ('ramen','rain','finish'):
        skyline()
        if k=='ramen':
            for i in range(8):
                x=(i*149+t*48)%1192-157
                B(x,77,146,48,'#c8d5f2',8)
                B(x,114,146,6,'#ef407a')
                for a in range(6):
                    B(x+5+a*23,84,18,23,navy,2)
                    B(x+7+a*23,86,14,17,cream,2)
                    if (i+a)%3:O(x+14+a*23,101,5,7,'#604b6b')
            B(0,125,820,12,navy)
            for i in range(4):
                x=(i*280-t*75)%1120-105
                P([(x,136),(x+57,136),(x+37,162),(x+37,247),(x+19,247),(x+19,162)],'#353054')
                B(x+17,136,5,108,'#645786')
            for i in range(9):
                B((i*140-t*300)%1260-103,322,75,4,'#b1a4cd')
            x=303+104*sin(t*.34)+82*ease((p-.1)*5)
            y=260+1.4*sin(t*12)
            O(x,y+24,134,13,dark)
            P([(x+89,y-24),(820,y-43),(820,y+12)],'#b88570')
            B(x-120,y-46,241,63,'#b4255e',18)
            B(x-118,y-44,237,47,rose,14)
            P([(x-107,y-42),(x-78,y-99),(x+33,y-99),(x+83,y-42)],rose)
            P([(x-94,y-49),(x-71,y-92),(x+27,y-92),(x+67,y-49)],'#293558')
            P([(x+18,y-88),(x+26,y-88),(x+57,y-53),(x+46,y-53)],sky)
            B(x-27,y-95,8,50,rose)
            B(x-105,y-23,207,6,cream)
            B(x-6,y-40,21,5,navy,2)
            B(x+89,y-35,29,13,cream,5)
            B(x-118,y-36,12,18,'#ff3c4e',3)
            B(x-24,y-112,48,14,gold,5)
            O(x-8,y-17,24,20,cream)
            P([(x-23,y-21),(x+8,y-21),(x+1,y-9),(x-15,y-9)],'#d73356')
            for a in (-78,74):wheel(x+a,y+12,23)
            for i in range(100):
                xx=(137*i-t*185)%850
                yy=(i*91+t*411)%360
                L([(xx,yy),(xx-6,yy+13)],'#adabd8',.8)
            B(21,18,224,59,navy,13)
            T(38,38,'BROTH',15,cream,'lm')
            B(38,55,189,8,'#38436a',4)
            B(38,55,188-(80*ease(u*4) if j==2 else 80 if j>2 else 0),8,mint if j<2 else gold,4)
        else:
            for i in range(74):
                x=9+(i*113)%805
                y=(i*73+t*(2+i%7))%366
                r=1.5+i%5
                O(x,y,r,r,'#49477b')
                O(x-r*.22,y-r*.27,r*.48,r*.48,'#b8d0fb')
            for i in range(41):
                for m in range(2):B(i*20,288+m*10,20,10,snow if (m+i)%2 else navy)
            for i,c in enumerate([mint,rose,gold][:3 if k=='finish' else 2]):
                x=[196,397,622][i] if k=='finish' else 276+267*i
                y=85+165*p+10*sin(t*1.7+pi*i)
                if k=='finish':y=96+([247,224,302][i]-96)*(ease((u-.12*i)*1.72) if j==0 else 1)
                r=30
                if i==2 and j>=1:
                    zoom=ease(u*2.5) if j==1 else 1
                    r+=37*zoom
                    y-=103*zoom
                L([(x+3*sin(n*.15+i),n) for n in range(0,int(y)+1,3)],mix(c,navy,.4),5)
                drop(x,y,r,c)
                if i==2 and j>=2:
                    for n in range(6):
                        O(x+25*sin(n*4),y+23*cos(n*3.6),8,5,'#a0c864')
                if i!=2: T(x,y+4,'AB'[i],19,cream)
            tag('PHOTO FINISH' if k=='finish' and j<2 else 'WINNER   /   RAMEN BROTH' if k=='finish' else 'FORMULA DRIP',410,332,302,gold)
    elif k in ('sun','bridge'):
        grad(0,0,820,218,'#976990','#ffd499')
        x=96+630*p if k=='sun' else 600
        y=130-86*sin(pi*p) if k=='sun' else 67
        O(x,y,44,44,'#ffc986')
        O(x,y,35,35,cream)
        mountains()
        if k=='bridge':
            grad(0,259,820,101,'#ebada0','#307795')
            for i in range(95):
                a=(i*39+18*t)%860-22
                B(a,263+93*(sin(i*27)*.5+.5),5+i%22,1.6,['#91b6c2',cream,'#ce9f9b'][i%3])
            for s in (1,-1):
                edge=410-259*s
                for i in range(11):
                    tree(edge-s*(21+16*i),211,33+i*6+16*sin(i*6.7),'#253755')
                P([(edge,207),(edge-s*180,207),(edge-s*180,360),(edge-s*46,360)],'#543c56')
                for i in range(5):
                    a=edge-s*36*i
                    P([(a,211),(a-28*s,211),(a-s*66,360),(a-s*52,360)],['#a56060','#764453'][i%2])
                B(edge-155 if s==1 else edge,200,155,13,navy)
            if j>=3:
                n=6 if j>3 else min(6,1+int(max(0,u)*8))
                for i in range(n):
                    a=151+i*86.33
                    L([(a,205),(a+43,133),(a+86.33,205),(a,205)],'#672d48',10)
                    L([(a,202),(a+43,130),(a+86.33,202),(a,202)],'#ec784d',6)
                    if i:L([(a-43,130),(a+43,130)],gold,5)
                    for b,h in ((a,202),(a+43,130)):O(b,h,4,4,cream)
                    B(a,206,87,12,navy)
                    B(a,210,87,2,'#c46154')
            if j>=5:
                a=75+668*ease((p-.69)/.30)
                B(a-67,145,127,47,gold,8)
                B(a+51,168,29,23,gold,4)
                B(a-65,176,138,4,navy)
                for i in range(6):
                    B(a-61+i*20,151,17,20,navy,3)
                    B(a-60+i*20,152,15,9,sky,2)
                for dx in [-41,48]:wheel(a+dx,191,10)
            tag(['MIND THE GAP','BUILD PHASE','LOAD TEST'][0 if j<3 else 1 if j<5 else 2])
        else:
            for side in (-1,1):
                for i in range(13):
                    tree(410+side*(182+i*22),282,50+8*i+37*cos(i*7),'#24304c')
            B(0,273,820,87,'#ffe6d2')
            P([(235,275),(572,275),(572+410-x,360),(235+410-x,360)],'#ae8aa4')
            for a in range(7):
                B(224-a*8,264+a*9,372+a*16,9,'#483851')
                B(224-a*8,264+a*9,372+a*16,3,'#efba87')
            for i in range(7):
                a=255+i*49
                B(a,160,47,105,'#663343')
                B(a+7,175,38,75,'#ffbc70')
                for n in range(5):B(a+7+n*8,175,2,77,'#834346')
                for n in range(7):B(a+7,175+n*12,38,2,'#834346')
            for i in range(5):
                a=246+i*80
                B(a,153,12,111,'#a13d38')
                B(a+2,155,3,105,'#f38b52')
                B(a-4,253,20,13,navy)
            for n in range(3):
                w=212-47*n
                v=161-40*n
                B(410-w*.66,v-13,w*1.32,34,'#a74938')
                for q in range(-6,7):B(406+q*w*.1,v,9,20,gold)
                def roof(h):return v-39*(1-abs(h)**.58)-21*h**8
                pts=[(410+w*i/30,roof(i/30)) for i in range(-30,31)]
                P(pts+[(410+w*.81,v+4),(410-w*.81,v+4)],navy)
                L(pts,'#efae68',3)
                L([(410-w*.81,v+3),(410+w*.81,v+3)],gold,3)
            B(407,15,6,31,navy)
            O(410,17,6,6,gold)
            for a in (285,536):
                L([(a,167),(a,190)],navy,2)
                O(a,201,11,17,'#fa5b39')
                O(a,201,6,14,gold)
            B(371,182,79,81,navy)
            for r,c in [(34,'#edac58'),(29,'#a46542'),(23,'#eac06b'),(11,'#64393a')]:O(410,221,r,r,c)
            if j==2:
                for n in range(3):ring(410,221,36+(t*42+n*22)%64,cream,1)
            for i in range(32):
                a=(i*79+t*34)%820
                b=(i*149+t*20)%360
                O(a,b,2,1.6,cream)
    elif k=='label':
        grad(0,0,820,360,'#151331','#825986')
        for a in range(13):
            x=(a*80-t*10)%960-40
            O(x,109+55*sin(a),17,17,'#69538a')
        grad(0,291,820,69,'#c4809a','#382848',19)
        x=985-1150*ease((u-.66)*3) if j==0 else -165 if j<3 else 985-575*ease(u) if j==3 else 410
        for i in range(-3,5):
            a=x+i*257
            if not -100<a<920:continue
            c=gold if i==0 else '#8671cb' if i%2 else '#3fc3bf'
            O(a+8,298,104,9,'#482842')
            O(a,288,72,13,'#aaa6cb')
            B(a-78,69,156,222,c,21)
            for m in range(39):
                h=m/38
                B(a-78+4*m,89,4,185,mix(c,navy,.6*abs(2*h-1)**3))
            O(a,74,71,12,'#dedcf2')
            O(a,74,63,8,'#6c6884')
            O(a+28,74,15,6,navy)
            O(a,73,15,5,snow)
            O(a,73,10,3,'#6c6884')
            for n in range(24):
                xx=a+64*cos(34*n)
                yy=99+174*(n*7%25)/25
                O(xx,yy,2,2,cream)
            B(a-77,138,154,79,navy)
            if i==0:
                T(a,160,"LEFTY'S",26,mint)
                T(a,193,'LEMONADE',18,gold)
            else:T(a,177,'FIZZ',24,cream)
            O(a,247,23,23,cream)
            O(a,247,20,20,c)
            for n in range(8):L([(a,247),(a+20*cos(n*pi/4),247+20*sin(n*pi/4))],cream,2)
            B(a-60,92,4,37,cream,2)
        tag('SLOW REPLAY' if j>=3 else 'WATCH CLOSELY',410,329)
    elif k in ('shader','metal','test'):
        grad(0,0,820,360,'#151530','#34294e')
        for i in range(2):
            x=32+i*390
            T(x+182,32,(['REFERENCE','METAL'] if k=='metal' else ['REFERENCE','PORT'] if k=='test' else ['STILL WATER','RIPPLES'])[i],18,cream)
            B(x-3,56,367,241,'#736392',9)
            grad(x,59,361,126,'#302d6a','#ef82a7')
            grad(x,184,361,110,'#633d78','#142141')
            drift=24*sin(t*.62) if k!='test' or j>=1 else 0
            bad=i==1 and ((k=='metal' and j in (2,3)) or (k=='test' and j in (1,2)))
            O(x+262+drift,115,27,27,cream)
            for n in range(12):
                a=x+7+n*28+drift*.2
                h=17+28*(1+sin(4*n))
                B(a,184-h,30,h,'#343161')
                for b in range(int(h/11)):B(a+4,189-h+11*b,15,3,'#825583')
            # Build the reflection from the same facade samples as the skyline.
            for n,c in enumerate([rose,mint,gold]):
                a=83+n*93+drift
                h=[62,112,78][n]
                B(x+a-29,184-h,58,h,navy)
                B(x+a-25,188-h,50,h-4,c)
                for b in range(1,int(h/9)):
                    B(x+a-26,184-h+9*b,52,3,navy)
                B(x+a-12,184-h,5,h,navy)
                B(x+a+19,184-h,4,h,navy)
                for b in range(0,h-4,2):
                    ripple=0 if k=='shader' and not i else (3+.08*b)*sin(b*.43+t*3)+4*cos(b+t*6)
                    center=x+(361-a if bad else a)+ripple
                    L([(center-24,187+b),(center+24,187+b)],mix(c,navy,round(b/140,1)),1 if b%9<3 else 2)
            for b in range(43):
                v=x+13+(b*71+t*8)%333
                B(v,190+98*(b*19%43)/43,10,1,'#dd9bc4')
            L([(x,184),(x+361,184)],cream,2)
        msg='STILL WATER    /    RIPPLING SURFACE'
        if k=='test':msg='CAMERA B   /   MISMATCH' if bad else 'BOTH ANGLES PASS' if j>=3 else 'CAMERA A   /   PASS'
        if k=='metal':msg='REFLECTION REVERSED' if bad else 'DirectX  +  Vulkan     →     Metal'
        T(410,329,msg,21,rose if bad else mint)
    elif k=='chip':
        grad(0,0,820,360,'#0b2336','#173c49')
        for s in (-1,1):
            for i in range(17):
                x=410+s*135
                y=52+i*16
                track=[(x,y),(x+s*(35+abs(8-i)*4),y),(x+s*(70+abs(8-i)*4),y+(i-8)*5),(x+s*(210+(i%3)*18),y+(i-8)*5)]
                L(track,'#348b85',3)
                O(*track[-1],5,5,gold)
                a=(t*1.2+i*.43)%3
                m=int(a)
                O(*[h+(q-h)*(a-m) for h,q in zip(track[m],track[m+1])],3,3,mint)
            for i in range(6):
                x=410+s*(218+i%2*80)
                y=41+i*49
                B(x-22,y-10,44,20,navy,3)
                for b in [-23,16]:B(x+b,y-10,7,20,'#cfad87',2)
                B(x-11,y-6,22,3,'#425975')
        for i in range(26):
            for a in (257,540):B(a,54+10*i,24,4,gold,1)
            for a in (29,308):B(284+10*i,a,5,24,gold,1)
        for r,c in [(144,navy),(138,'#9fbaca'),(132,'#405477'),(120,'#192443')]:B(410-r,180-r,2*r,2*r,c,13)
        for a in range(8):
            for b in range(8):
                B(304+27*a,74+27*b,23,23,['#334565','#2f3557','#22505b'][(a*b)%3],3)
        B(296,147,228,67,navy,6)
        T(410,180,'AMD' if j<2 else 'Which chip?',32)
    elif k in ('loop','score','access','drawing','inspect'):
        grad(0,0,820,360,'#11213c','#273451')
        for i in range(34):L([(25*i,0),(25*i,360)],'#324460',.65)
        for i in range(15):L([(0,25*i),(820,25*i)],'#324460',.65)
        for x in (19,801):
            for y in (20,340):
                L([(x-6,y),(x+6,y)],sky,1)
                L([(x,y-6),(x,y+6)],sky,1)
        if k=='loop':
            phase=(t*.98)%4
            ring_color='#7583ab'
            L([(410+254*cos(a*pi/100),180+117*sin(a*pi/100)) for a in range(201)],ring_color,2)
            for i,word in enumerate(['Build','Run','Compare','Revise']):
                a=(i-1)*pi/2
                x=410+254*cos(a)
                y=180+117*sin(a)
                c=[mint,gold,rose,sky][i]
                B(x-91,y-32,182,64,c if i==int(phase) else '#465579',16)
                B(x-88,y-29,176,58,navy,13)
                T(x-62,y,'0'+str(i+1),16,c)
                T(x+15,y,word,19)
            a=(phase-1)*pi/2
            if abs(cos(a))<.91 and abs(sin(a))<.91:O(410+254*cos(a),180+117*sin(a),6,6,gold)
            O(410,180,68,68,navy)
            for i in range(48):
                a=i*pi/24-pi/2
                L([(410+58*cos(a),180+58*sin(a)),(410+63*cos(a),180+63*sin(a))],mint if i<=phase*12 else '#45456b',3)
            T(410,167,'ONE',18,cream)
            T(410,193,'TASK',18,mint)
        elif k=='score':
            for i,(name,val,c) in enumerate([('Max effort',60.8,'#c5abff'),('Persistent mode',76.5,mint)]):
                y=69+108*i
                T(57,y,name,23,snow,'lm')
                B(57,y+23,555,28,navy,6)
                amount=1 if j>=3 else ease((u-.45*i)*4) if j==2 else 0
                if amount:
                    B(57,y+23,val*5.55*amount,28,c,6)
                    T(751,y+37,f'{val}%',30,c,'rm')
                for m in range(1,10):B(57+55.5*m,y+23,2,28,navy)
            for m in range(5):T(57+138.75*m,251,str(25*m)+'%',14,sky)
            tag('+15.7 percentage points' if j>=3 else 'KernelGen 1P',410,311,306,gold)
        elif k=='access':
            for i,name in enumerate(['ChatGPT','Codex','API']):
                x=169+i*241
                y=162+4*sin(t*2+i)
                c=[mint,rose,gold][i]
                B(x-102,y-102,204,204,'#4a5878',16)
                B(x-100,y-100,200,200,navy,14)
                for q in range(3):O(x-78+q*15,y-81,4,4,[rose,gold,mint][q])
                L([(x-100,y-63),(x+100,y-63)],'#465579',1)
                if i==0:
                    for n in range(2):
                        B(x-67+n*32,y-43+n*39,100,32,[mint,'#59638e'][n],10)
                        for a in range(3):O(x-36+a*17+n*32,y-26+n*39,4,4,navy)
                elif i==1:
                    for n in range(4):
                        B(x-63+(n%2)*16,y-39+17*n,44+14*n,7,[sky,c][n%2],3)
                    B(x+44,y+12,7,9,cream)
                else:
                    for a in (-1,1):
                        L([(x+a*56,y-11),(x+a*30,y-11)],c,2)
                        O(x+a*56,y-11,7,7,c)
                    T(x,y-10,'{ }',35,c)
                T(x,y+62,name,23,c)
            tag('Try a task you can verify.' if j else 'LAUNCH AVAILABILITY',410,316,315)
        elif k=='drawing' and j<3:
            a=.68+.52*sin(t*.85)
            def proj(x,y,z=0):
                return 410+x*cos(a)+z*sin(a),170+y*.94-(x*sin(a)-z*cos(a))*.34
            for z,c in [(38,sky),(0,'#96dbdc')]:
                face=[proj(x,y,z) for x,y in [(-180,-88),(180,-88),(180,88),(-180,88)]]
                if z==0:
                    for i in (1,2):
                        P([back[i],back[(i+1)%4],face[(i+1)%4],face[i]],['#297089','#427d9e'][i-1])
                P(face,c)
                L(face+[face[0]],cream,2)
                back=face
            for h in (-95,95):
                def bore(z):return [proj(h+26*cos(i*pi/32),26*sin(i*pi/32),z) for i in range(64)]
                front=bore(0)
                P(front,'#296681')
                # Show the visible overlap of the near and far apertures.
                dx=38*sin(a)/cos(a)
                dy=38*.34/(.94*cos(a))
                inner=[]
                for x,y in [(26*cos(i*pi/32),26*sin(i*pi/32)) for i in range(64)]:
                    if (x-dx)**2+(y-dy)**2<=26**2:inner.append(proj(h+x,y))
                    if (x+dx)**2+(y+dy)**2<=26**2:inner.append(proj(h+x,y,38))
                if inner:
                    from math import atan2
                    cx=sum(x for x,y in inner)/len(inner)
                    cy=sum(y for x,y in inner)/len(inner)
                    if len(inner)>2:P(sorted(inner,key=lambda q:atan2(q[1]-cy,q[0]-cx)),navy)
                L(front+[front[0]],cream,2)
            tag('MOUNTING PLATE',410,325)
        else:
            video=k=='inspect' and j>=3
            if video:
                B(40,31,740,298,navy,16)
                T(410,58,'ILLUSTRATIVE WALKTHROUGH',17,gold)
            for x,w in [(267,340),(654,38)]:
                B(x-w/2,105,w,151,mint)
                B(x-w/2+3,108,w-6,145,navy)
                L([(x-w/2,98),(x-w/2,79),(x+w/2,79),(x+w/2,98)],gold,1)
                for s in [-1,1]:
                    a=x+s*w/2
                    L([(a-s*7,75),(a,79),(a-s*7,83)],gold,2)
            for x in (177,357):
                ring(x,180,24,mint,3)
                L([(x-37,180),(x+37,180)],sky,1)
                L([(x,145),(x,215)],sky,1)
            for y in (156,204):
                for x in range(635,672,10):L([(x,y),(x+5,y)],snow,1)
            T(267,279,'FRONT',17)
            T(654,279,'SIDE',17)
            if k=='inspect':
                x=97+(t*90)%596
                L([(x,95),(x,264)],gold,2)
                if video:
                    B(80,304,660,5,'#425170')
                    B(80,304,660*((t*.13)%1),5,mint)
                    ring(177 if int(t*.5)%2 else 357,180,39,gold,2)
    elif k in ('court','sound','path'):
        grad(0,0,820,360,'#101834','#354c7b')
        for side in (0,1):
            for i in range(5):
                y=57+i*51
                x=12+side*742
                B(x,y-9,54,32,'#152743',6)
                for n in range(4):
                    a=x+8+12*n
                    B(a-5,y+6,10,10,[rose,sky,mint,gold][(n+i)%4],4)
                    O(a,y+3,3,4,'#f3c098')
            for n in range(5):
                a=96+600*side+8*n
                B(a,20,6,12,cream,2)
        if k=='path' and j==0:
            for i in range(3):
                for n in range(48):
                    x=88+n*13.5
                    y=182+22*i
                    O(x,y,4,5,['#56769c','#6d93aa','#496e94'][(i+n)%3])
                    B(x-5,y+5,10,10,'#496189',3)
            B(86,242,640,27,'#175065')
            for i in range(16):B(86+40*i,242,1,27,mint)
