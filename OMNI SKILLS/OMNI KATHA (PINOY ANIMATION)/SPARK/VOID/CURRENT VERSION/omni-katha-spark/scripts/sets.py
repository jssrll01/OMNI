"""Backgrounds. Ground line is y=0. Adults are about 440 units tall; the house is about 1250."""
import random
from characters import O,P,C,E
def rect(x,y,w,h,fill,sw=5,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{O}" stroke-width="{sw}" {extra}/>'

def house(x,night=False):
    win='#f6d77a' if night else '#79aabf'
    out=rect(x-520,-900,1040,900,'#d6c49a')
    out+=''.join(f'<path d="M{x-520} {y}H{x+520}" stroke="#00000022" stroke-width="3"/>' for y in range(-860,0,60))
    out+=P(f'M{x-610} -880 L{x-440} -1250 L{x+440} -1250 L{x+610} -880 Z','#964a42',w=7)
    out+=''.join(P(f'M{x+i*44} -1244 L{x+i*60} -886',s='#00000030',w=4) for i in range(-9,10))
    out+=rect(x-110,-560,220,560,'#7a4f30',7)+C(x+70,-270,14,'#e0bd85',O,4)
    for wx in (-420,210):
        out+=rect(x+wx,-620,220,240,win,7)+P(f'M{x+wx+110} -620v240 M{x+wx} -500h220')
    return out

def outside(night=False):
    sky=('#18203f','#3a3f66') if night else ('#9fc6d6','#ece5c8')
    out=(f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
         f'<stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect x="-4000" y="-3500" width="8000" height="3500" fill="url(#sky)"/>')
    r=random.Random(3)
    if night: out+=''.join(C(r.randint(-2000,2000),r.randint(-2200,-1100),3,'#fff') for _ in range(90))+C(900,-1400,80,'#f4f0d8')
    else: out+=''.join(E(cx,cy,150,55,'#ffffffaa') for cx,cy in ((-900,-1350),(300,-1500),(1300,-1250)))
    out+=house(-150,night)+house(1350,night)+house(-1650,night)
    out+=P('M640 0 V-1150 M560 -1100 H720',s='#6b5a45',w=22)+P('M-2000 -1040 Q-700 -900 640 -1100 Q1300 -940 2400 -1080',s=O,w=4)
    out+=f'<rect x="-4000" y="0" width="8000" height="2000" fill="{"#5d5763" if night else "#bdad94"}"/>'+P('M-4000 0H4000',w=6)
    return out

def inside(night=False):
    out=f'<rect x="-4000" y="-3500" width="8000" height="3500" fill="{"#57506b" if night else "#cdb892"}"/>'
    out+=rect(-520,-640,260,300,'#1d2547' if night else '#9fc6d6',8)+P('M-390 -640v300 M-520 -490h260')
    out+=rect(230,-560,230,560,'#7a4f30',7)+C(265,-270,13,'#e0bd85',O,4)
    out+=rect(-140,-560,180,130,'#e8dcc0')+P('M-120 -450 L-70 -520 L-40 -480 L-10 -515 L20 -450',s='#6b7f5a')
    out+=f'<rect x="-4000" y="0" width="8000" height="2000" fill="{"#4a3b3a" if night else "#9c7a58"}"/>'+P('M-4000 0H4000',w=6)
    return out

SETS={'outside_day':lambda:outside(),'outside_night':lambda:outside(True),
      'inside_day':lambda:inside(),'inside_night':lambda:inside(True)}

def room(night=False):
    out=f'<rect x="-4000" y="-3500" width="8000" height="3500" fill="{"#57506b" if night else "#cdb892"}"/>'
    out+=f'<rect x="-4000" y="0" width="8000" height="2000" fill="{"#4a3b3a" if night else "#9c7a58"}"/>'+P('M-4000 0H4000',w=6)
    return out
SETS['room_day']=lambda:room(); SETS['room_night']=lambda:room(True)


# =====================================================================================
# Universal story-based background system (added; the legacy SETS above are unchanged)
#   bg can be: a legacy name ("outside_day"), "<place>_<time>" ("farm_dusk", "forest_fog_night",
#   "hospital_room_night"), or a dict {"place":"market","time":"day","weather":"rain","add":[...]}.
#   Geometry depends only on the place (never on time/weather), so the same place always looks the
#   same across scenes. Run `python scripts/sets.py` to list places, times, layers and features.
# =====================================================================================
import re, zlib, math

def ES(x,y,rx,ry,fill,w=5): return E(x,y,rx,ry,fill,f'stroke="{O}" stroke-width="{w}"')

def _mix(c,t,f):
    c=c.lstrip('#'); t=t.lstrip('#')
    a=[int(c[i:i+2],16) for i in (0,2,4)]; b=[int(t[i:i+2],16) for i in (0,2,4)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*f) for x,y in zip(a,b))

TIMES={'day':dict(sky=('#9fc6d6','#ece5c8'),f=0.0,tint='#20234a',lit=False),
       'dawn':dict(sky=('#7d97c2','#f7cfa6'),f=0.10,tint='#4a3a6a',lit=False),
       'dusk':dict(sky=('#5a5a96','#f2a56a'),f=0.22,tint='#3a2a5a',lit=True),
       'night':dict(sky=('#18203f','#3a3f66'),f=0.58,tint='#10143a',lit=True)}
WEATHERS=('clear','rain','fog')
GROUNDS={'grass':'#9cba62','forest_floor':'#6f8f4a','dirt':'#a98a62','mud':'#7a6246','road':'#706b72','sand':'#e3cf9c',
         'stone':'#b9b2a6','snow':'#eef2f6'}
FLOORS={'wood':'#9c7a58','tile':'#cfd3d6','concrete':'#8c8c90','carpet':'#7d5b6b'}

class _Cx:
    def __init__(self,time,weather,seed):
        d=TIMES[time]; self.time=time; self.f=d['f']+(0.12 if weather=='rain' else 0); self.tint=d['tint']; self.sky=d['sky']
        self.lit=d['lit'] or weather=='rain' and time!='day'; self.weather=weather; self.rng=random.Random(seed); self.lights=[]; self.n=0
    def uid(self,p): self.n+=1; return f'{p}{self.n}'
    def dim(self,svg):          # darken every 6-digit colour toward the time-of-day tint (alpha colours are left alone)
        if self.f<=0: return svg
        return re.sub(r'#[0-9a-fA-F]{6}\b',lambda m:_mix(m.group(0),self.tint,self.f),svg)
    def light(self,svg): self.lights.append(svg)

def _tree(x,s=1.0,c1='#4f8a45',c2='#67a357'):
    return (f'<g transform="translate({x} 0) scale({s})">'+P('M-34 0 C-30 -200 -24 -330 -60 -480 L60 -480 C26 -330 30 -200 34 0Z','#8a5a38',w=6)
            +C(-125,-620,150,c1,O,6)+C(130,-640,150,c1,O,6)+C(0,-770,170,c1,O,6)+C(-70,-540,125,c1,O,6)+C(95,-540,125,c1,O,6)
            +C(-130,-660,85,c2)+C(110,-690,80,c2)+C(10,-820,90,c2)+'</g>')
def _small_tree(x,s,col='#7fae6a'):
    return (f'<g transform="translate({x} 0) scale({s})">'+P('M-30 0 C-26 -150 -20 -240 -50 -330 L50 -330 C20 -240 26 -150 30 0Z','#8a5a38',w=8)
            +C(-100,-430,110,col,O,8)+C(100,-440,110,col,O,8)+C(0,-540,125,col,O,8)+'</g>')
def _palm(x,s=1.0,lean=1):
    o=P(f'M{x} 0 C{x+30*lean*s} -250 {x+10*lean*s} -450 {x+70*lean*s} -640','none','#8a6a42',w=26*s)+P(f'M{x} 0 C{x+30*lean*s} -250 {x+10*lean*s} -450 {x+70*lean*s} -640','none',O,w=3)
    tx,ty=x+70*lean*s,-640
    for a in (-160,-120,-80,-40,0,30,150):
        o+=f'<g transform="translate({tx} {ty}) rotate({a})">'+P('M0 0 Q90 -50 190 0 Q90 -20 0 0Z','#4f8a45',w=4)+'</g>'
    return o+C(tx-14,ty+14,18,'#7a5230',O,3)+C(tx+14,ty+18,18,'#7a5230',O,3)

# ---- outdoor layers: each returns svg in world units (ground y=0) ----
def L_celestial(cx,**k):
    r=random.Random(3); o=''
    if cx.time=='night': o+=''.join(C(r.randint(-2000,2000),r.randint(-2200,-1100),3,'#fff') for _ in range(90))+C(900,-1400,80,'#f4f0d8')+C(930,-1420,70,cx.sky[0])
    elif cx.time=='day': o+=C(-900,-1500,150,'#fff7c4aa')+C(-900,-1500,95,'#fff3b0')
    else: o+=C(1000,-620,170,'#fff0b0aa')+C(1000,-620,105,'#ffe48a')
    return o
def L_clouds(cx,**k):
    col={'day':'#ffffffaa','dawn':'#ffe9d8aa','dusk':'#f7c3a0aa','night':'#2c3360aa'}[cx.time]
    if cx.weather!='clear': col='#8a93a0cc' if cx.time!='night' else '#222845cc'
    return ''.join(E(x,y,170,60,col)+E(x+120,y+10,120,45,col) for x,y in ((-900,-1350),(300,-1500),(1300,-1250),(-300,-1150)))
def L_mountains(cx,**k): return E(-600,-30,1000,560,'#8fb0a8')+E(900,-30,900,640,'#7fa29c')+E(-1700,-30,900,480,'#86a9a2')
def L_hills(cx,**k): return E(-500,-30,1100,330,'#9db8a0')+E(900,-30,1000,290,'#8fb094')+E(-1500,-30,900,260,'#a6c0a2')
def L_far_trees(cx,**k): return ''.join(_small_tree(x,0.34+0.05*((x//170)%3)) for x in range(-1700,1800,170))
def L_forest(cx,**k):
    r=random.Random(21); o=''
    for x in range(-1900,1900,240): o+=_tree(x+r.randint(-40,40),r.uniform(1.0,1.4),'#3d6e3a','#4c8545')
    for x in range(-1800,1900,260): o+=_tree(x+r.randint(-30,30),r.uniform(0.85,1.15),'#4f8a45','#67a357')
    return o
def L_trees(cx,xs=(-330,330),size=1.0,**k): return ''.join(_tree(x,size) for x in xs)
def L_palms(cx,xs=(-600,700),size=1.0,**k): return ''.join(_palm(x,size,1 if i%2==0 else -1) for i,x in enumerate(xs))
def _win_lights(cx,x,y,w,h,col='#ffd96a'):
    if cx.lit: cx.light(rect(x,y,w,h,col,5)+P(f'M{x+w/2} {y}v{h} M{x} {y+h*0.45}h{w}'))
def L_house(cx,x=-150,**k):
    for wx in (-420,210): _win_lights(cx,x+wx,-620,220,240)
    return house(x,False)
def L_houses(cx,xs=(-150,1350,-1650),**k): return ''.join(L_house(cx,x) for x in xs)
def L_hut(cx,x=0,s=1.0,**k):
    g=f'<g transform="translate({x} 0) scale({s})">'
    g+=''.join(rect(px-14,-200,28,200,'#7a5a38',5) for px in (-170,-60,60,170))
    g+=rect(-220,-230,440,40,'#9b7a4a',6)+rect(-190,-440,380,210,'#c9a66b',6)
    g+=''.join(P(f'M{-190+i*38} -440 L{-190+i*38+38} -230',s='#a88548',w=3) for i in range(10))
    g+=rect(-40,-420,80,190,'#4a3524',5)+P('M-310 -420 L0 -720 L310 -420 Z','#b8913e',w=7)
    g+=''.join(P(f'M{i*38} -690 L{i*60} -430',s='#8a6c2c',w=3) for i in range(-6,7))
    g+=P('M-20 0 L-30 -200 M30 0 L40 -230 M-24 -60h58 M-27 -130h62',s='#6b4a2a',w=7)
    if cx.lit: cx.light(f'<g transform="translate({x} 0) scale({s})">'+rect(-40,-420,80,190,'#ffd96a',5)+'</g>')
    return g+'</g>'
def L_shops(cx,xs=(-900,-330,240,810),**k):
    cols=('#d9b99b','#b9c9d9','#d8c47e','#c9a0a0'); aw=('#c24455','#4a6fa5','#4f8a45','#d8a43a'); o=''
    for i,x in enumerate(xs):
        o+=rect(x-270,-800,540,800,cols[i%4],6)+rect(x-230,-740,460,90,aw[i%4],5)
        o+=rect(x-220,-480,200,290,'#9cc6d4',6)+rect(x+40,-420,150,420,'#7a4f30',6)+C(x+165,-200,10,'#e0bd85',O,3)
        o+=P(f'M{x-290} -540 L{x+290} -540 L{x+250} -470 L{x-250} -470 Z',aw[(i+1)%4],w=6)
        _win_lights(cx,x-220,-480,200,290)
    return o
def L_stalls(cx,xs=(-700,-150,400,950),**k):
    aw=('#c24455','#f2f2f2','#4a6fa5','#f2f2f2','#d8a43a','#f2f2f2'); o=''
    for i,x in enumerate(xs):
        c1=aw[(i*2)%6]; c2='#ffffff' if c1!='#f2f2f2' else '#c24455'
        o+=P(f'M{x-150} -170 V-430 M{x+150} -170 V-430',s='#6b4a2a',w=10)+rect(x-170,-190,340,190,'#9b6b3f',6)
        o+=''.join(C(x-110+j*44,-205,19,('#e45a3a','#f0c24a','#8fc050')[(i+j)%3],O,3) for j in range(6))
        for j in range(4): o+=P(f'M{x-190+j*95} -430 L{x-190+(j+1)*95} -430 L{x-175+(j+1)*95} -350 L{x-175+j*95} -350 Z',c1 if j%2==0 else c2,w=4)
    return o
def L_church(cx,x=0,**k):
    for wx in (-340,-130,210): _win_lights(cx,x+wx,-560,70,150,'#ffe8a0')
    o=rect(x-450,-700,900,700,'#e3dccb',7)+P(f'M{x-480} -690 L{x} -960 L{x+480} -690 Z','#8c5a4a',w=7)
    o+=rect(x-140,-1150,280,1150,'#ddd4c0',7)+P(f'M{x-170} -1140 L{x} -1450 L{x+170} -1140 Z','#8c5a4a',w=7)+P(f'M{x} -1450 V-1560 M{x-40} -1510 H{x+40}',w=9)
    o+=P(f'M{x-60} 0 V-300 Q{x} -400 {x+60} -300 V0 Z','#6b4a2a',w=6)
    o+=''.join(P(f'M{x+wx} -410 V-560 Q{x+wx+35} -600 {x+wx+70} -560 V-410 Z','#7aa7c8',w=5) for wx in (-340,-130,210))
    return o+P(f'M{x-40} -900 Q{x} -960 {x+40} -900 V-840 H{x-40} Z','#7aa7c8',w=5)
def L_school(cx,x=0,**k):
    for i in range(6): _win_lights(cx,x-620+i*220,-480,150,170)
    o=rect(x-700,-620,1400,620,'#d9cf9f',7)+rect(x-740,-690,1480,70,'#8c5a4a',7)
    o+=''.join(rect(x-620+i*220,-480,150,170,'#79aabf',6) for i in range(6))+rect(x-90,-380,180,380,'#7a4f30',7)
    return o+P(f'M{x+860} 0 V-920',s='#6b5a45',w=14)+rect(x+870,-910,170,100,'#c24455',4)+rect(x+870,-860,170,50,'#4a6fa5',0)
def L_building(cx,x=0,w=700,h=1000,color='#bfc6cc',**k):
    o=rect(x-w/2,-h,w,h,color,7)
    for r_ in range(int((h-300)//200)):
        for c_ in range(int(w//170)):
            wx=x-w/2+50+c_*170; wy=-h+60+r_*200; o+=rect(wx,wy,110,120,'#79aabf',5); _win_lights(cx,wx,wy,110,120)
    return o+rect(x-80,-300,160,300,'#4a5a66',7)
def L_fence(cx,x0=-1500,x1=1500,h=170,**k):
    o=P(f'M{x0} {-h*0.35}H{x1} M{x0} {-h*0.8}H{x1}',s='#8a6a42',w=9)
    return o+''.join(P(f'M{x} 0 V{-h}',s='#6b4a2a',w=12) for x in range(int(x0),int(x1),90))
def L_rice_field(cx,**k):
    o=rect(-4000,-170,8000,170,'#b9cf6a',0)
    o+=''.join(f'<rect x="{x}" y="-170" width="60" height="170" fill="#a8c45a"/>' for x in range(-3000,3000,120))
    return o+''.join(P(f'M{x} -20 q4 -40 0 -60 M{x+14} -20 q6 -30 12 -50',s='#7a9a3a',w=3) for x in range(-1500,1500,60))+P('M-4000 -170H4000',w=4)
def L_river(cx,**k):
    o=rect(-4000,-260,8000,260,'#6fa8c8',0)+P('M-4000 -260H4000',w=5)
    return o+''.join(P(f'M{x} {y} q30 -18 60 0 t60 0',s='#d6ecf6',w=4) for x in range(-1600,1600,260) for y in (-60,-130,-200))
def L_sea(cx,**k):
    o=rect(-4000,-520,8000,520,'#4f8fb8',0)+rect(-4000,-520,8000,120,'#7fb4d0',0)+P('M-4000 -520H4000',w=4)
    return o+''.join(P(f'M{x} {y} q30 -18 60 0 t60 0',s='#e3f2fa',w=4) for x in range(-1600,1600,240) for y in (-90,-190,-300,-410))
def L_banca(cx,x=700,**k):
    return (P(f'M{x-180} -300 Q{x} -250 {x+180} -300 L{x+140} -250 Q{x} -215 {x-140} -250 Z','#c9964a',w=6)+P(f'M{x-120} -300 V-520 M{x} -300 V-480',s='#6b4a2a',w=7)
            +P(f'M{x-230} -230 H{x+230} M{x-150} -250 V-230 M{x+150} -250 V-230',s='#8a6a42',w=8)+P(f'M{x-120} -520 L{x+60} -470 L{x-120} -430 Z','#f2f2f2',w=4))
def L_bridge(cx,x=0,**k):
    o=rect(x-800,-330,1600,50,'#8a6a4a',6)+P(f'M{x-800} -430H{x+800}',s='#6b4a2a',w=9)
    o+=''.join(P(f'M{px} -330V-430',s='#6b4a2a',w=9) for px in range(int(x-800),int(x+801),100))
    return o+''.join(rect(px-18,-280,36,280,'#7a5a38',5) for px in (x-650,x-220,x+220,x+650))
def L_lamp_posts(cx,xs=(-500,700),**k):
    o=''
    for x in xs:
        o+=P(f'M{x} 0 V-560 Q{x} -620 {x+50} -620',s='#3a3a44',w=14)+C(x+60,-600,22,'#f2e6a0' if cx.lit else '#cfd3d6',O,4)
        if cx.lit: cx.light(C(x+60,-600,150,'#ffe9a044')+C(x+60,-600,70,'#ffe9a066'))
    return o
def L_cemetery(cx,**k):
    o=rect(-1400,-130,2800,130,'#9a958f',6)+''.join(P(f'M{x} -140 V-260 M{x-15} -140 H{x+15}',s='#6b6560',w=8) for x in range(-1400,1400,140))
    r=random.Random(8)
    for x in range(-1300,1400,210):
        if r.random()<.55: o+=P(f'M{x-45} 0 V-190 Q{x} -250 {x+45} -190 V0 Z','#a9a49e',w=6)
        else: o+=P(f'M{x} 0 V-300 M{x-55} -220 H{x+55}',s='#8a857f',w=18)+P(f'M{x} 0 V-300 M{x-55} -220 H{x+55}',s=O,w=3)
    return o
def L_rocks(cx,**k): return ''.join(ES(x,-70,r_*1.4,r_,'#8a8790',6) for x,r_ in ((-700,90),(-420,60),(560,110),(850,70),(260,50)))
def L_cave(cx,**k):
    o=rect(-4000,-1500,8000,1500,'#4a4650',0)+''.join(ES(x,y,140,90,'#5a5660',5) for x,y in ((-900,-700),(-300,-1000),(500,-800),(1000,-1100),(-1300,-1150),(250,-500)))
    o+=E(0,-250,400,340,'#0e0c14')+P('M-400 -250 Q-350 -560 0 -600 Q350 -560 400 -250',s=O,w=8)
    return o+''.join(P(f'M{x} -1500 L{x+40} -1180 L{x+80} -1500 Z','#3c3944',w=4) for x in range(-1600,1700,220))
def L_lane_marks(cx,**k): return ''.join(rect(x,80,150,18,'#e8e2c8',0) for x in range(-1800,1900,320))
def L_rain(cx,**k):
    r=random.Random(5); return ''.join(P(f'M{x} {y} l-26 90',s='#cfe3f0aa',w=3) for x,y in ((r.randint(-1900,1900),r.randint(-1500,150)) for _ in range(260)))
def L_fog(cx,**k): return rect(-4000,-760,8000,860,'#e8edf0',0,'opacity=".42"')+rect(-4000,-300,8000,420,'#e8edf0',0,'opacity=".35"')

OUT_LAYERS={'mountains':L_mountains,'hills':L_hills,'far_trees':L_far_trees,'forest':L_forest,'trees':L_trees,'palms':L_palms,'house':L_house,
            'houses':L_houses,'hut':L_hut,'shops':L_shops,'stalls':L_stalls,'church':L_church,'school':L_school,'building':L_building,
            'fence':L_fence,'rice_field':L_rice_field,'river':L_river,'sea':L_sea,'banca':L_banca,'bridge':L_bridge,'lamp_posts':L_lamp_posts,
            'cemetery':L_cemetery,'rocks':L_rocks,'cave':L_cave,'lane_marks':L_lane_marks}

# ---- indoor features: each takes (cx,x,**kw), ground y=0, walls fill the screen ----
def F_window(cx,x,w=240,h=300,y=-640,**k):
    cx.light(rect(x,y,w,h,cx.sky[1],8)+P(f'M{x+w/2} {y}v{h} M{x} {y+h/2}h{w}'))
    return P(f'M{x-14} {y-14}h{w+28}v{h+28}h{-w-28}Z','#7a4f30',w=8)
def F_door(cx,x,**k): return rect(x,-560,230,560,k.get('color','#7a4f30'),7)+C(x+35,-270,13,'#e0bd85',O,4)
def F_shelves(cx,x,**k):
    o=rect(x,-620,300,620,'#8a6a42',7)
    for i in range(3):
        y=-600+i*200; o+=P(f'M{x} {y+180}H{x+300}',w=6)+''.join(rect(x+14+j*30,y+60,24,120,('#c24455','#4a6fa5','#d8a43a','#4f8a45')[(i+j)%4],3) for j in range(9))
    return o
def F_bed(cx,x,color='#c9d6e8',**k): return rect(x,-210,420,150,'#8a6a42',7)+rect(x+10,-290,330,100,color,6)+rect(x+14,-330,110,60,'#ffffff',5)+rect(x-20,-340,40,340,'#6b4a2a',6)+rect(x+400,-250,40,250,'#6b4a2a',6)
def F_table(cx,x,w=360,**k): return rect(x,-300,w,40,'#9b6b3f',6)+rect(x+30,-260,28,260,'#7a5230',5)+rect(x+w-58,-260,28,260,'#7a5230',5)+rect(x+w/2-25,-345,50,45,'#e8e2c8',4)
def F_sofa(cx,x,color='#7d5b8a',**k): return rect(x,-260,420,160,color,7)+rect(x-30,-340,60,240,color,7)+rect(x+390,-340,60,240,color,7)+rect(x+30,-420,360,160,color,7)+rect(x+20,-100,28,100,'#4a3524',4)+rect(x+372,-100,28,100,'#4a3524',4)
def F_kitchen(cx,x,**k):
    o=rect(x,-330,520,330,'#c9b79c',7)+rect(x-6,-350,532,30,'#8a6a42',6)+rect(x+300,-380,150,50,'#b9c3cc',5)+rect(x+30,-780,460,210,'#a98a62',7)
    return o+P(f'M{x+260} -780v210',w=5)+''.join(P(f'M{x+60+i*90} -570 V-480',s='#6b4a2a',w=6)+ES(x+60+i*90,-460,26,32,'#9aa3ab',4) for i in range(4))
def F_blackboard(cx,x,**k): return rect(x,-640,560,300,'#2f4a3c',9)+rect(x-8,-345,576,20,'#8a6a42',5)+rect(x+30,-355,60,10,'#f2f2f2',2)
def F_desks(cx,x,n=3,**k): return ''.join(rect(x+i*210,-240,150,26,'#9b6b3f',5)+rect(x+i*210+55,-214,40,214,'#7a5230',5)+rect(x+i*210+120,-150,70,24,'#7a5230',4)+rect(x+i*210+170,-150,18,150,'#6b4a2a',3) for i in range(n))
def F_pews(cx,x,n=4,**k): return ''.join(rect(x+i*180,-220,150,60,'#7a4f30',6)+rect(x+i*180,-300,150,80,'#8a5a38',6)+rect(x+i*180+20,-160,20,160,'#5a3a20',4)+rect(x+i*180+110,-160,20,160,'#5a3a20',4) for i in range(n))
def F_altar(cx,x,**k):
    o=rect(x,-260,420,260,'#e8dcc0',7)+rect(x-20,-285,460,28,'#8a6a42',6)+P(f'M{x+210} -740 V-420 M{x+150} -650 H{x+270}',s='#6b4a2a',w=18)
    for cxx in (x+40,x+380):
        o+=rect(cxx-10,-370,20,85,'#f2f2f2',3)
        if cx.lit or cx.time!='day': cx.light(C(cxx,-390,28,'#ffd96a99')+C(cxx,-385,11,'#ffcf4a'))
    return o
def F_hospital_bed(cx,x,**k): return rect(x,-230,430,70,'#e8eef2',7)+rect(x+10,-270,300,50,'#bcd6e6',5)+rect(x-8,-340,36,340,'#9aa3ab',6)+rect(x+412,-260,36,260,'#9aa3ab',6)+P(f'M{x+500} 0 V-560 Q{x+500} -600 {x+450} -590',s='#9aa3ab',w=9)+rect(x+470,-520,60,80,'#e8eef2',5)
def F_counter(cx,x,**k): return rect(x,-300,560,300,'#9b6b3f',7)+rect(x-10,-325,580,28,'#7a5230',6)+rect(x+400,-400,90,75,'#6f7a84',5)+rect(x+40,-800,480,420,'#8a6a42',7)+''.join(rect(x+60+j*38,-760+(j%3)*130,30,90,('#c24455','#4a6fa5','#d8a43a')[j%3],3) for j in range(12))
def F_lamp(cx,x,**k):
    if cx.lit or cx.time!='day': cx.light(E(x,-470,170,230,'#ffe9a033')+C(x,-430,60,'#ffe9a077'))
    return P(f'M{x} 0 V-420',s='#4a4a54',w=10)+P(f'M{x-48} -420 L{x-30} -520 H{x+30} L{x+48} -420 Z','#e8d9a8',w=6)
def F_curtains(cx,x,w=240,**k): return rect(x-34,-690,70,380,'#b04a5a',6)+rect(x+w-36,-690,70,380,'#b04a5a',6)+P(f'M{x-40} -700H{x+w+40}',s='#6b4a2a',w=9)
def F_desk(cx,x,**k): return rect(x,-300,420,36,'#7a5230',6)+rect(x+20,-264,40,264,'#6b4a2a',5)+rect(x+360,-264,40,264,'#6b4a2a',5)+rect(x+140,-420,150,100,'#9aa3ab',6)+rect(x+170,-440,90,20,'#79aabf',4)
def F_stairs(cx,x,n=8,**k): return ''.join(rect(x+i*70,-(i+1)*60,70+0,(i+1)*60,'#8a6a42',5) for i in range(n))
def F_painting(cx,x,y=-480,**k): return rect(x,y,150,110,'#e8dcc0',6)+P(f'M{x+14} {y+90} L{x+55} {y+35} L{x+85} {y+70} L{x+105} {y+50} L{x+136} {y+90}',s='#6b7f5a',w=5)
def F_clock(cx,x,y=-700,**k): return C(x,y,48,'#f6f1e0',O,6)+P(f'M{x} {y}V{y-30} M{x} {y}L{x+22} {y+8}',w=5)
def F_bars(cx,x,w=520,**k): return ''.join(P(f'M{x+i*52} -700V0',s='#4a4a54',w=12) for i in range(int(w//52)+1))+P(f'M{x-10} -690H{x+w+10} M{x-10} -10H{x+w+10}',s='#4a4a54',w=14)
def F_rug(cx,x,w=520,**k): return ES(x+w/2,30,w/2,30,'#b04a5a',5)
IN_FEATURES={'window':F_window,'door':F_door,'shelves':F_shelves,'bed':F_bed,'table':F_table,'sofa':F_sofa,'kitchen':F_kitchen,
             'blackboard':F_blackboard,'desks':F_desks,'pews':F_pews,'altar':F_altar,'hospital_bed':F_hospital_bed,'counter':F_counter,
             'lamp':F_lamp,'curtains':F_curtains,'desk':F_desk,'stairs':F_stairs,'painting':F_painting,'clock':F_clock,'bars':F_bars,'rug':F_rug}

PLACES={
 # outdoor
 'farm':dict(kind='outdoor',ground='grass',layers=['mountains','hills','far_trees']),
 'orchard':dict(kind='outdoor',ground='grass',layers=['mountains','hills','far_trees',('trees',dict(xs=(-330,330)))]),
 'rice_field':dict(kind='outdoor',ground='grass',layers=['mountains','rice_field',('hut',dict(x=900))]),
 'house_front':dict(kind='outdoor',ground='grass',layers=['hills',('house',dict(x=-150)),('fence',dict(x0=-1500,x1=-700)),('trees',dict(xs=(700,),size=1.1))]),
 'village':dict(kind='outdoor',ground='dirt',layers=['mountains','far_trees','houses']),
 'village_street':dict(kind='outdoor',ground='dirt',layers=['hills','houses',('fence',dict(x0=-1100,x1=1100,h=140))]),
 'nipa_village':dict(kind='outdoor',ground='dirt',layers=['mountains',('hut',dict(x=-300)),('hut',dict(x=700,s=0.8)),('palms',dict(xs=(-900,1100)))]),
 'forest':dict(kind='outdoor',ground='forest_floor',layers=['forest']),
 'forest_path':dict(kind='outdoor',ground='dirt',layers=['forest',('rocks',{})]),
 'river':dict(kind='outdoor',ground='grass',layers=['mountains','river','far_trees']),
 'bridge':dict(kind='outdoor',ground='grass',layers=['hills','river',('bridge',dict(x=0)),'far_trees']),
 'beach':dict(kind='outdoor',ground='sand',layers=['sea',('banca',dict(x=700)),('palms',dict(xs=(-800,500,1200)))]),
 'mountain_trail':dict(kind='outdoor',ground='dirt',layers=['mountains','rocks',('trees',dict(xs=(-800,900),size=0.9))]),
 'market':dict(kind='outdoor',ground='stone',layers=['hills',('shops',dict(xs=(-900,-330,240,810))),'stalls']),
 'town_street':dict(kind='outdoor',ground='road',layers=['shops','lamp_posts','lane_marks']),
 'plaza':dict(kind='outdoor',ground='stone',layers=['hills',('church',dict(x=0)),'lamp_posts',('trees',dict(xs=(-900,900)))]),
 'church_exterior':dict(kind='outdoor',ground='grass',layers=['hills',('church',dict(x=0)),('fence',dict(x0=-1400,x1=1400,h=140)),('trees',dict(xs=(-900,900)))]),
 'school_yard':dict(kind='outdoor',ground='dirt',layers=['hills',('school',dict(x=0)),('trees',dict(xs=(-1000,1100),size=0.9)),('fence',dict(x0=-1500,x1=-800,h=140))]),
 'cemetery':dict(kind='outdoor',ground='grass',layers=['hills',('trees',dict(xs=(-1000,1000),size=0.95)),'cemetery']),
 'cave':dict(kind='outdoor',ground='stone',layers=['cave']),
 'highway':dict(kind='outdoor',ground='road',layers=['mountains','far_trees','lane_marks']),
 'building_exterior':dict(kind='outdoor',ground='stone',layers=[('building',dict(x=0,w=760,h=1000)),('building',dict(x=-700,w=520,h=760,color='#c9bda8')),('building',dict(x=700,w=520,h=860,color='#b9c4d0')),'lamp_posts']),
 # indoor
 'room':dict(kind='indoor',wall='#cdb892',floor='wood',features=[]),
 'living_room':dict(kind='indoor',wall='#cdb892',floor='wood',features=[('window',-520),('curtains',-520),('door',420),('sofa',-120),('painting',-80,dict(y=-640)),('lamp',330),('shelves',700),('rug',-160)]),
 'bedroom':dict(kind='indoor',wall='#c9c3d6',floor='wood',features=[('window',-420),('curtains',-420),('bed',-40),('lamp',-560),('door',560),('painting',200,dict(y=-640)),('clock',-100,dict(y=-760))]),
 'kitchen':dict(kind='indoor',wall='#e3d8b8',floor='tile',features=[('window',-640),('kitchen',-250),('table',350),('door',860),('clock',100,dict(y=-860))]),
 'classroom':dict(kind='indoor',wall='#e6dfc3',floor='wood',features=[('blackboard',-280),('desks',-420,dict(n=4)),('window',560),('door',900),('clock',700,dict(y=-760))]),
 'hospital_room':dict(kind='indoor',wall='#dfe8ea',floor='tile',features=[('window',-620),('hospital_bed',-180),('door',640),('lamp',-720),('clock',420,dict(y=-760))]),
 'office':dict(kind='indoor',wall='#d9d6cc',floor='carpet',features=[('window',-640),('desk',-200),('shelves',420),('door',900),('painting',-300,dict(y=-760)),('clock',150,dict(y=-860))]),
 'shop':dict(kind='indoor',wall='#e0cfa8',floor='wood',features=[('counter',-250),('door',560),('window',900),('clock',-420,dict(y=-860))]),
 'church_interior':dict(kind='indoor',wall='#e3dccb',floor='tile',features=[('window',-640,dict(w=140,h=420,y=-760)),('window',-100,dict(w=140,h=420,y=-760)),('altar',-260),('pews',-700,dict(n=4)),('window',440,dict(w=140,h=420,y=-760))]),
 'hallway':dict(kind='indoor',wall='#d3c6a8',floor='wood',features=[('door',-700),('door',-100),('door',500),('painting',-380,dict(y=-640)),('lamp',320),('stairs',900)]),
 'library':dict(kind='indoor',wall='#c8b48a',floor='wood',features=[('shelves',-700),('shelves',-380),('shelves',-60),('table',400),('window',800),('lamp',330)]),
 'attic':dict(kind='indoor',wall='#8f7a5f',floor='wood',features=[('window',-120,dict(w=180,h=200,y=-720)),('shelves',-600),('table',250,dict(w=300))]),
 'cellar':dict(kind='indoor',wall='#6f6a70',floor='concrete',features=[('stairs',-700),('shelves',-120),('door',500),('lamp',250)]),
 'jail_cell':dict(kind='indoor',wall='#8f8f94',floor='concrete',features=[('bars',-300),('bed',-700),('window',500,dict(w=150,h=100,y=-760))]),
 'restaurant':dict(kind='indoor',wall='#d9b99b',floor='wood',features=[('window',-640),('table',-300),('table',250),('counter',700),('door',-900),('lamp',60)]),
}
_ALIASES={'bukid':'farm','taniman':'farm','sala':'living_room','kwarto':'bedroom','silid':'bedroom','kusina':'kitchen','palengke':'market',
          'paaralan':'school_yard','simbahan':'church_exterior','sementeryo':'cemetery','kagubatan':'forest','ilog':'river','dagat':'beach',
          'ospital':'hospital_room','opisina':'office','tindahan':'shop','gubat':'forest'}

def _seed(name): return zlib.crc32(name.encode())

def build_set(spec):
    """spec: {'place':..., 'time':..., 'weather':..., optional 'ground','wall','floor','layers','features','add'}"""
    place=spec.get('place'); base=dict(PLACES[place]) if place else {}
    for k in ('kind','ground','wall','floor','layers','features'):
        if k in spec: base[k]=spec[k]
    base['layers']=list(base.get('layers',[]))+list(spec.get('add',[])) if base.get('kind','outdoor')=='outdoor' else base.get('layers',[])
    base['features']=list(base.get('features',[]))+(list(spec.get('add',[])) if base.get('kind')=='indoor' else [])
    time=spec.get('time','day'); weather=spec.get('weather','clear')
    if time not in TIMES: raise ValueError(f'time must be one of {list(TIMES)}')
    if weather not in WEATHERS: raise ValueError(f'weather must be one of {list(WEATHERS)}')
    cx=_Cx(time,weather,_seed(place or repr(base.get('layers'))+repr(base.get('features'))))
    kind=base.get('kind','outdoor')
    if kind=='outdoor':
        g=cx.uid('sky'); sky=(f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{cx.sky[0]}"/><stop offset="1" stop-color="{cx.sky[1]}"/></linearGradient></defs>'
                              f'<rect x="-4000" y="-3500" width="8000" height="3500" fill="url(#{g})"/>')
        out=sky+L_celestial(cx)+L_clouds(cx)
        sc=''
        for item in base.get('layers',[]):
            name,kw=(item,{}) if isinstance(item,str) else item
            if name not in OUT_LAYERS: raise ValueError(f'unknown layer "{name}". Available: {sorted(OUT_LAYERS)}')
            if name in ('lane_marks',): continue
            sc+=OUT_LAYERS[name](cx,**kw)
        gcol=GROUNDS[base.get('ground','grass')]
        sc+=f'<rect x="-4000" y="0" width="8000" height="2000" fill="{gcol}"/>'+P('M-4000 0H4000',w=6)
        if any((i if isinstance(i,str) else i[0])=='lane_marks' for i in base.get('layers',[])): sc+=L_lane_marks(cx)
        sc+=''.join(P(f'M{x} 0 q6 -26 0 -44 M{x+12} 0 q8 -20 14 -34',s='#00000030',w=4) for x in range(-900,900,97)) if base.get('ground','grass') in ('grass','forest_floor') else ''
        out+=cx.dim(sc)+''.join(cx.lights)
        if weather=='rain': out+=L_rain(cx)
        if weather=='fog': out+=L_fog(cx)
        return out
    # indoor
    wall=base.get('wall','#cdb892'); floor=FLOORS[base.get('floor','wood')]
    sc=f'<rect x="-4000" y="-3500" width="8000" height="3500" fill="{wall}"/>'
    sc+=f'<rect x="-4000" y="0" width="8000" height="2000" fill="{floor}"/>'+P('M-4000 0H4000',w=6)
    if base.get('floor')=='tile': sc+=''.join(P(f'M{x} 0 L{x*1.35} 400',s='#00000018',w=3) for x in range(-2000,2000,170))
    for item in base.get('features',[]):
        name,x,kw=(item[0],item[1],item[2] if len(item)>2 else {}) if not isinstance(item,str) else (item,0,{})
        if name not in IN_FEATURES: raise ValueError(f'unknown feature "{name}". Available: {sorted(IN_FEATURES)}')
        sc+=IN_FEATURES[name](cx,x,**kw)
    out=cx.dim(sc)+''.join(cx.lights)
    if weather=='fog': out+=rect(-4000,-3500,8000,3500,'#e8edf0',0,'opacity=".18"')
    return out

def _parse(bg):
    """'forest_fog_night' -> ('forest','night','fog');  'hospital_room' -> ('hospital_room','day','clear')."""
    t=bg; time='day'; weather='clear'
    for tt in TIMES:
        if t.endswith('_'+tt): time=tt; t=t[:-len(tt)-1]; break
    for w in WEATHERS[1:]:
        if t.endswith('_'+w): weather=w; t=t[:-len(w)-1]; break
    t=_ALIASES.get(t,t)
    return t,time,weather

def resolve(bg):
    """Return a zero-argument function that draws the background for `bg`."""
    if isinstance(bg,dict):
        spec=dict(bg)
        if 'place' in spec: spec['place']=_ALIASES.get(spec['place'],spec['place'])
        if 'place' in spec and spec['place'] not in PLACES: raise KeyError(f'unknown place "{spec["place"]}". Places: {sorted(PLACES)}')
        return lambda:build_set(spec)
    if bg in SETS: return SETS[bg]
    place,time,weather=_parse(bg)
    if place not in PLACES: raise KeyError(f'unknown background "{bg}". Legacy: {sorted(SETS)}. Places: {sorted(PLACES)} + _day/_dawn/_dusk/_night (+ _rain/_fog), or a dict spec.')
    return lambda:build_set(dict(place=place,time=time,weather=weather))

def is_outdoor(bg):
    if isinstance(bg,dict): return bg.get('kind',PLACES.get(_ALIASES.get(bg.get('place'),bg.get('place')),{}).get('kind','outdoor'))=='outdoor'
    if bg in SETS: return bg.startswith('outside')
    return PLACES[_parse(bg)[0]]['kind']=='outdoor'

if __name__=='__main__':
    print('TIMES   :',', '.join(TIMES)); print('WEATHER :',', '.join(WEATHERS)); print('GROUNDS :',', '.join(GROUNDS)); print('FLOORS  :',', '.join(FLOORS))
    print('PLACES (outdoor):',', '.join(k for k,v in PLACES.items() if v['kind']=='outdoor'))
    print('PLACES (indoor) :',', '.join(k for k,v in PLACES.items() if v['kind']=='indoor'))
    print('OUTDOOR LAYERS  :',', '.join(sorted(OUT_LAYERS))); print('INDOOR FEATURES :',', '.join(sorted(IN_FEATURES))); print('LEGACY          :',', '.join(sorted(SETS)))
