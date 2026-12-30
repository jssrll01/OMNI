#!/usr/bin/env python3
"""OMNI KATHA SPARK: python spark.py story.txt check|board|video  (format: see SKILL.md)
Env: FPS=24  RES=720  T0/T1=seconds (partial render)  OUT=file.mp4"""
import sys,os,re,math,io,json,base64,html,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from characters import character,TYPES,BOUNDS
from sets import resolve
from PIL import Image

FPS=int(os.environ.get('FPS',24)); RES=int(os.environ.get('RES',720))
RATIOS={'9:16':(9,16),'16:9':(16,9),'1:1':(1,1),'4:5':(4,5)}
SHOTS={'wide':(1400,-500),'med':(950,-340),'close':(640,-330)}   # visible height, centre y
MOODS='neutral happy worried shocked suspicious laugh angry sad smug shades sneer proud dismiss'.split()
ARMS='down up point chest face hip out'.split()
O='stroke="#1a0608" stroke-width="6" stroke-linejoin="round"'
def R(x,y,w,h,f,r=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {O}/>'
def D(d,f='none'): return f'<path d="{d}" fill="{f}" {O}/>'
def Ci(x,y,r,f): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {O}/>'
PROPS={  # drawn around (0,0) on the ground
 'key':Ci(-35,-25,22,'#e0b84a')+D('M-13 -25H55 M35 -25v22 M52 -25v18'),
 'letter':R(-55,-78,110,75,'#f6f1e0')+D('M-55 -76L0 -35L55 -76'),
 'note':R(-35,-90,70,88,'#fff')+D('M-20 -68h40 M-20 -48h40 M-20 -28h25'),
 'box':R(-70,-100,140,100,'#c98a4b')+R(-80,-125,160,30,'#d99b5a')+R(-10,-125,20,125,'#c24455',0),
 'phone':R(-30,-105,60,105,'#2b2b33',10)+R(-22,-92,44,72,'#8fd0f0'),
 'photo':R(-55,-110,110,105,'#fff')+R(-42,-97,84,62,'#9fc6d6')+Ci(0,-66,15,'#a65a2f'),
 'ring':Ci(0,-22,22,'none')+D('M0 -44l-14 -16h28z','#bfeaff'),
 'money':R(-60,-55,120,55,'#8fbf7a')+Ci(0,-28,15,'#cfe8b8'),
 'bag':R(-55,-85,110,85,'#8a5a38',18)+D('M-28 -85q28 -55 56 0'),
 'cup':R(-25,-60,50,60,'#fff')+D('M25 -48q34 14 0 32'),
 'flashlight':R(-60,-32,80,30,'#555b66')+R(20,-42,35,50,'#e0b84a'),
 'footprint':''.join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="14" fill="#3a241c" opacity=".75"/>' for x,y in ((-90,8),(0,28),(90,8))),
 'plant':R(-40,-60,80,60,'#b86a45')+D('M0 -60V-130 M0 -90q-45 -5 -55 -45q45 0 55 45 M0 -105q45 -5 55 -45q-45 0 -55 45','#67a357'),
 'wilted':R(-40,-60,80,60,'#b86a45')+D('M0 -60q5 -60 45 -45 M45 -105q35 5 30 50q-35 -5 -30 -50','#9a8a4a'),
}

def parse(path):
    p=dict(ratio='9:16',audio=None,places={},lines=[]); cast={}
    for n,raw in enumerate(open(path,encoding='utf-8'),1):
        s=raw.strip()
        if not s or s.startswith('#'): continue
        if '|' not in s:
            m=re.match(r'(ratio|audio)\s+(\S.*)$',s)
            if m: p[m[1]]=m[2].strip(); continue
            m=re.match(r'([\w-]+)\s*=\s*(\S+)$',s)
            if m: p['places'][m[1]]=m[2]; continue
            sys.exit(f'line {n}: cannot read "{s}"')
        f=[x.strip() for x in s.split('|',4)]
        if len(f)!=5: sys.exit(f'line {n}: need place | shot focus | cast | props | narration')
        place,shot,who,props,text=f
        if place not in p['places']: sys.exit(f'line {n}: unknown place "{place}"')
        shot,_,focus=(shot or 'med').partition(' ')
        if shot not in SHOTS: sys.exit(f'line {n}: shot must be {list(SHOTS)}')
        if who:       # empty cast = same as the previous line in this place
            chars=[]
            if who!='-':
                for c in who.split(';'):
                    name,_,rest=c.strip().partition('=')
                    if name not in TYPES: sys.exit(f'line {n}: unknown character "{name}" {list(TYPES)}')
                    a=[x.strip() for x in rest.split(',')]+['']*4
                    x0,_,x1=a[0].partition('>')
                    mood,left,right=a[1] or 'neutral',a[2] or 'down',a[3] or 'down'
                    talk=mood.endswith('*'); mood=mood.rstrip('*')
                    if mood not in MOODS or left not in ARMS or right not in ARMS: sys.exit(f'line {n}: bad mood or arm in "{c.strip()}"')
                    chars.append(dict(type=name,x=float(x0 or 0),to=float(x1 or x0 or 0),mood=mood,left=left,right=right,talk=talk))
        else:
            chars=[dict(c,x=c['to'],talk=False) for c in cast.get(place,[])]
        cast[place]=chars
        pr=[]
        for q in (props.split(';') if props not in ('','-') else []):
            name,_,pos=q.strip().partition('@'); a=(pos or '0').split(',')
            if name not in PROPS: sys.exit(f'line {n}: unknown prop "{name}" {sorted(PROPS)}')
            pr.append((name,float(a[0]),float(a[1]) if len(a)>1 else 0))
        p['lines'].append(dict(place=place,shot=shot,focus=focus.strip(),chars=chars,props=pr,text=text))
    if not p['lines']: sys.exit('no scene lines')
    if p['ratio'] not in RATIOS: sys.exit(f'ratio must be {list(RATIOS)}')
    for k in p['places']: resolve(p['places'][k])
    return p

def timing(p):
    """Scene times from narration pauses; estimated from word count when there is no audio."""
    L=p['lines']
    if not p['audio']:
        t=0
        for s in L:
            d=max(2,len(s['text'].split())/2.3); s['start'],s['end']=t,t+d; t+=d
        return []
    log=subprocess.run(['ffmpeg','-i',p['audio'],'-af','silencedetect=noise=-32dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
    m=re.search(r'Duration: (\d+):(\d+):([\d.]+)',log)
    if not m: sys.exit(f'cannot read audio {p["audio"]}')
    total=int(m[1])*3600+int(m[2])*60+float(m[3])
    st=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',log)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
    pauses=[(a+b)/2 for a,b in zip(st,en) if a>0.1 and b<total-0.1]
    w=[len(s['text']) for s in L]; acc=prev=0; edges=[0]; guessed=[]
    for i,x in enumerate(w[:-1]):
        acc+=x; want=total*acc/sum(w)
        near=[q for q in pauses if q>prev+0.6 and abs(q-want)<1.8]
        prev=min(near,key=lambda q:abs(q-want)) if near else max(want,prev+0.6)
        if not near: guessed.append(i+1)
        edges.append(prev)
    edges.append(total)
    for i,s in enumerate(L): s['start'],s['end']=edges[i],edges[i+1]
    return guessed

def size(p):
    a,b=RATIOS[p['ratio']]; k=RES/min(a,b); return int(a*k)//2*2,int(b*k)//2*2
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def mix(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))

def cameras(p):
    """Per scene: (start, end) camera as (cx,cy,view_height). Same place = continuous; new place = straight cut."""
    W,H=size(p); asp=W/H; prev=None; warn=[]
    for n,s in enumerate(p['lines'],1):
        vh,cy=SHOTS[s['shot']]
        if asp>1: vh*=.8
        f=next((c for c in s['chars'] if c['type']==s['focus']),None)
        if s['focus'] and not f:
            pr=next((q for q in s['props'] if q[0]==s['focus']),None)
            if pr: fx=pr[1]; cy=pr[2]-vh*.15
            else: fx=0; warn.append(f'scene {n}: focus "{s["focus"]}" is not on screen')
        elif f:
            fx=f['to']
            if s['shot']=='close': cy=-BOUNDS[f['type']][1]*.68
        else:
            xs=[c['to'] for c in s['chars']] or [0]; fx=(min(xs)+max(xs))/2
        if s['shot']!='close' and s['chars']:      # widen so everyone fits
            need=2*max(abs(c[k]-fx)+BOUNDS[c['type']][0] for c in s['chars'] for k in ('x','to'))
            vh=max(vh,need/asp)
        tgt=(fx,cy,vh); push=(fx,cy,vh*.93)
        start=prev if prev and p['lines'][n-2]['place']==s['place'] else (fx,cy,vh*1.06)
        s['cam']=(start,tgt,push); prev=push
    return warn

def camera(s,t):
    a,b,c=s['cam']; lt=t-s['start']; dur=s['end']-s['start']; move=min(.8,dur*.5)
    if lt<move: return mix(a,b,ease(lt/move))
    return mix(b,c,ease((lt-move)/max(.01,dur-move)))

class Painter:
    """One headless browser; every unique drawing is rasterised once, then composited with PIL."""
    def __init__(self):
        from playwright.sync_api import sync_playwright
        self.pw=sync_playwright().start(); self.b=self.pw.chromium.launch(); self.pg=self.b.new_page(); self.cache={}
    def png(self,inner,box,k):
        x,y,w,h=box; W,H=max(1,round(w*k)),max(1,round(h*k))
        self.pg.set_viewport_size({'width':W,'height':H})
        self.pg.set_content(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{x} {y} {w} {h}" preserveAspectRatio="none" style="display:block">{inner}</svg></body>')
        return Image.open(io.BytesIO(self.pg.screenshot(omit_background=True))).convert('RGBA')
    def get(self,key,inner,box,k):
        if key not in self.cache: self.cache[key]=self.png(inner,box,k)
        return self.cache[key]
    def close(self): self.b.close(); self.pw.stop()

class Scene:
    def __init__(self,paint,p,s):
        self.paint,self.s=paint,s; self.W,self.H=size(p); asp=self.W/self.H
        rects=[(cx-vh*asp/2,cy-vh/2,cx+vh*asp/2,cy+vh/2) for cx,cy,vh in s['cam']]
        x0,y0=min(r[0] for r in rects),min(r[1] for r in rects); x1,y1=max(r[2] for r in rects),max(r[3] for r in rects)
        self.k=min(self.H/min(c[2] for c in s['cam']),4000/max(x1-x0,y1-y0))
        self.box=(x0,y0,x1-x0,y1-y0)
        self.bg=paint.png(resolve(p['places'][s['place']])(),self.box,self.k)
    def put(self,img,sprite,wx,wy):
        img.paste(sprite,(round((wx-self.box[0])*self.k),round((wy-self.box[1])*self.k)),sprite)
    def frame(self,t,level):
        s=self.s; u=ease((t-s['start'])/(s['end']-s['start'])); img=self.bg.copy()
        for n,c in enumerate(s['chars']):
            x=c['x']+(c['to']-c['x'])*u; half,tall,shadow=BOUNDS[c['type']]
            q=(t-1+n*.6)%3.0; head=(0,0,0)
            if q<.5:      # jelly "pitik": every 3 s, lasts 0.5 s
                e=math.exp(-7.5*q)*min(1,q/.035); sh=e*math.sin(14*math.pi*q)
                head=(round(e*math.cos(7*math.pi*q),2),round(6*sh,1),round(2.5*sh,1))
            blink=((t+n*1.7)%3.1)<.12
            mouth=round(min(level,1)*3)/3 if c['talk'] else 0
            step=round(math.sin(t*11)*2)/2 if c['x']!=c['to'] and u<.999 else 0
            key=(c['type'],c['mood'],c['left'],c['right'],head,blink,mouth,step,self.k)
            if key not in self.paint.cache:
                g=character(c['type'],'a',c['mood'],c['left'],c['right'],head,mouth=mouth,blink=blink,step=step)
                sh=f'<ellipse cx="0" cy="4" rx="{shadow*1.05:.0f}" ry="12" fill="#000" opacity=".22"/>'
                self.paint.get(key,sh+g,(-half-40,-tall-40,2*half+80,tall+80),self.k)
            bob=2.5*math.sin(t*3+n*1.7)      # breathing
            self.put(img,self.paint.cache[key],x-half-40,-tall-40+min(0,bob))
        for name,x,y in s['props']:
            spr=self.paint.get(('prop',name,self.k),PROPS[name],(-150,-180,300,240),self.k)
            self.put(img,spr,x-150,y-180)
        cx,cy,vh=camera(s,t); vw=vh*self.W/self.H; k=self.k
        l=(cx-vw/2-self.box[0])*k; tp=(cy-vh/2-self.box[1])*k
        box=(max(0,l),max(0,tp),min(img.width,l+vw*k),min(img.height,tp+vh*k))
        return img.resize((self.W,self.H),Image.BILINEAR,box=box).convert('RGB')

def loudness(path):
    import numpy as np
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(float); n=8000//FPS
    v=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,max(0,len(x)-n),n)] or [0])
    return v/(np.percentile(v,95)+1)

def main():
    if len(sys.argv)!=3 or sys.argv[2] not in ('check','board','video'): sys.exit(__doc__)
    path,mode=sys.argv[1],sys.argv[2]; out=os.environ.get('OUT')
    out=os.path.abspath(out) if out else None
    os.chdir(os.path.dirname(os.path.abspath(path))); p=parse(os.path.basename(path))
    guessed=timing(p); warn=cameras(p); L=p['lines']
    if guessed: warn.append(f'no pause found after scenes {guessed}: verify their timing')
    for n,s in enumerate(L,1): print(f"{n:02d} {s['start']:6.2f}-{s['end']:6.2f} {s['place']:8} {s['text']}")
    print('\n'.join(warn) or 'check OK')
    if mode=='check': return
    paint=Painter()
    if mode=='board':
        cols=min(4,len(L)); W,H=size(p); tw=270; th=round(tw*H/W); rows=math.ceil(len(L)/cols)
        cells=''
        for i,s in enumerate(L):
            im=Scene(paint,p,s).frame(s['start']+(s['end']-s['start'])*.6,0); b=io.BytesIO(); im.resize((tw,th)).save(b,'JPEG',quality=82)
            cells+=(f'<figure style="margin:0;width:{tw}px"><img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}">'
                    f'<figcaption style="font:13px sans-serif"><b>{i+1}.</b> {html.escape(s["text"])}</figcaption></figure>')
        paint.pg.set_viewport_size({'width':cols*(tw+12)+12,'height':400})
        paint.pg.set_content(f'<body style="margin:12px;display:flex;flex-wrap:wrap;gap:12px;align-items:flex-start;background:#fff">{cells}</body>')
        paint.pg.screenshot(path=out or 'storyboard.jpg',full_page=True,type='jpeg',quality=82); print(out or 'storyboard.jpg')
    else:
        W,H=size(p); total=L[-1]['end']; t0=float(os.environ.get('T0',0)); t1=min(total,float(os.environ.get('T1',total)))
        lv=loudness(p['audio']) if p['audio'] else []
        audio=['-ss',str(t0),'-i',p['audio'],'-c:a','aac','-b:a','128k'] if p['audio'] else []
        out=out or 'video.mp4'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',*audio,
            '-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart','-t',str(t1-t0),out],stdin=subprocess.PIPE)
        cur=None; sc=None; i=0
        for n in range(round(t0*FPS),round(t1*FPS)):
            t=n/FPS
            while i<len(L)-1 and t>=L[i]['end']: i+=1
            if cur!=i:
                cur=i; sc=Scene(paint,p,L[i])
                if len(paint.cache)>600: paint.cache.clear()
            ff.stdin.write(sc.frame(t,float(lv[n]) if n<len(lv) else 0).tobytes())
        ff.stdin.close()
        if ff.wait(): sys.exit('ffmpeg failed')
        print(out)
    paint.close()
main()
