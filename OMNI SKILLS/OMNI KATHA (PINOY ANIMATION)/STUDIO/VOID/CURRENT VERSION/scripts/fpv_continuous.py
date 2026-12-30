#!/usr/bin/env python3
"""Continuous one-world FPV renderer (v2.1).  python scripts/fpv_continuous.py project.json check|still|bg|chars|assemble
Same fields as fpv.py, plus:
  each scene: "st": station x in the world; chars/props x are WORLD x (station included); each prop has a stable "id",
              optional "behind": true (floor item drawn behind characters), "remove_offscreen": true
  "events": {"lamp_off":[[t0,t1]], "day":[[in0,in1,out0,out1]]}
Nothing is removed or teleported while the camera can see it. Delete chars3d/ after any change (bg3d/ too if camera/world changed)."""
import sys,json,math,subprocess,numpy as np
import render as R, render3d as M
from characters import character,BOUNDS
P=json.load(open(sys.argv[1])); K=P['camera']; W,H=R.size(P); TAN=math.tan(math.radians(18)); FOC=(H/2)/TAN
AUDIO=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(sys.argv[1])),P['audio'])
def cam(t):
    t=max(K[0][0],min(K[-1][0],t)); k=next((n for n in range(len(K)-1) if t<=K[n+1][0]),len(K)-2); a,b=K[k],K[k+1]
    h=b[0]-a[0]; u=(t-a[0])/h
    def v(j):
        def m(n):   # monotone tangents: no overshoot on long flights
            if n<=0 or n>=len(K)-1: return 0
            d0=(K[n][j]-K[n-1][j])/(K[n][0]-K[n-1][0]); d1=(K[n+1][j]-K[n][j])/(K[n+1][0]-K[n][0])
            return 0 if d0*d1<=0 else 2*d0*d1/(d0+d1)
        return (2*u**3-3*u*u+1)*a[j]+(u**3-2*u*u+u)*h*m(k)+(-2*u**3+3*u*u)*b[j]+(u**3-u*u)*h*m(k+1)
    tx,ty,vh,az,el=[v(j) for j in range(1,6)]
    tx+=4*math.sin(t*1.1); ty+=3*math.sin(t*.8); az+=1.2*math.sin(t*.9)
    D=vh/2/TAN; az=math.radians(az); el=math.radians(el)
    return dict(pos=(tx+D*math.sin(az)*math.cos(el), ty+D*math.sin(el), D*math.cos(az)*math.cos(el)),look=(tx,ty,0.0))
def project(c,p):
    o=np.array(c['pos']); f=np.array(c['look'])-o; f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); v=np.array(p)-o; z=v@f
    return W/2+(v@r)/z*FOC, H/2-(v@u)/z*FOC, FOC/z
RAW=None
def level(t):
    global RAW
    if RAW is None: RAW=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',AUDIO,'-ac','1','-ar','8000','-f','s16le','-']),np.int16).astype(float)
    x=RAW[int(t*8000):int(t*8000)+266]; return min(1,float(np.sqrt((x*x).mean()))/5000) if len(x) else 0
def ramp(t,a,b): return max(0,min(1,(t-a)/(b-a)))
def state(t):
    ev=P.get('events',{})
    day=max([ramp(t,a,b)-ramp(t,c,d) for a,b,c,d in ev.get('day',[])] or [0])
    lit=0 if day>0.5 or any(a<t<b for a,b in ev.get('lamp_off',[])) else 1
    return dict(lit=lit,day=day)
import re,hashlib
def key_of(pr): return pr.get('id') or hashlib.md5(pr['svg'].encode()).hexdigest()[:8]
def onscreen(t,x,half=200):
    sx,_,z=project(cam(t),(x,250,0)); return z>0 and -half*z<sx<W+half*z
SIM=None
def simulate():
    """Nothing is ever removed or teleported while the camera can see it."""
    sc=P['scenes']; ents={}; frames=[]; i=0
    for n in range(int(round(sc[-1]['end']*30))):
        t=n/30
        while i<len(sc)-1 and t>=sc[i]['end']: i+=1
        S=sc[i]; st=S['st']; u=R.ease((t-S['start'])/(S['end']-S['start'])); want={}
        for c in S['chars']:
            x=c['x']+(c.get('to_x',c['x'])-c['x'])*u
            want[(st,c['id'])]=dict(x=x,y=0,k=1,c=c)
        for pr in S['props']:
            m=re.search(r"scale\(([\d.]+)\)",pr['svg']); key='prop:'+key_of(pr)
            want[(st,key)]=dict(x=pr['x'],y=pr['y'],k=float(m.group(1)) if m else 1,svg=re.sub(r"scale\([\d.]+\)","scale(1)",pr['svg']),behind=pr.get('behind',False),drop=pr.get('remove_offscreen',False))
        for key,w in want.items():
            e=ents.get(key); isc='c' in w
            if e is None or not (onscreen(t,e['x']) or onscreen(t,w['x'])):
                new=e is None; e=ents[key]=dict(w,t0=-9,fx=w['x'],fy=w['y'],fk=w['k'],born=-9,old=None,swap=-9,goal=(w['x'],w['y'],w['k']))
                if new and onscreen(t,w['x']):
                    e['born']=t
                    if isc: e.update(t0=t,fx=w['x']+(750 if w['x']>=st else -750),x=w['x']+(750 if w['x']>=st else -750))
            if (w['x'],w['y'],w['k'])!=e['goal']:
                if abs(w['x']-e['goal'][0])>15 or w['y']!=e['goal'][1] or w['k']!=e['goal'][2]:
                    e.update(t0=t,fx=e['x'],fy=e['y'],fk=e['k'])
                e['goal']=(w['x'],w['y'],w['k'])
            if not isc and w['svg']!=e['svg']: e.update(old=e['svg'],swap=t,svg=w['svg'])
            if isc: e['c']=w['c']
            e['talk']=isc and w['c'].get('talking',False)
        for key in list(ents):
            e=ents[key]
            if key not in want:
                e['talk']=False
                if 'c' in e:        # a character not in this line steps aside instead of blocking
                    gx,gy,gk=e['goal']
                    near=[w for k2,w in want.items() if k2[0]==key[0] and 'c' in w and abs(w['x']-gx)<235]
                    if near:
                        others=[w['x'] for k2,w in want.items() if k2[0]==key[0] and 'c' in w]
                        new=min(others)-260 if gx<=sum(others)/len(others) else max(others)+260
                        e.update(t0=t,fx=e['x'],fy=e['y'],fk=e['k'],goal=(new,gy,gk))
                if e.get('drop') and not onscreen(t,e['x']): del ents[key]; continue
                if key[0]==st and not onscreen(t,e['x'],400): del ents[key]; continue
        snap=[]
        for key,e in ents.items():
            q=R.ease((t-e['t0'])/1.0); gx,gy,gk=e['goal']
            prev=e['x']; e['x']=e['fx']+(gx-e['fx'])*q; e['y']=e['fy']+(gy-e['fy'])*q; e['k']=e['fk']+(gk-e['fk'])*q
            snap.append((key,dict(e),'c' in e and abs(e['x']-prev)>1.5))
        frames.append(snap)
    return frames
def chars_svg(p,i,t,tc):
    global SIM
    if SIM is None: SIM=simulate()
    C=cam(t); out=[]
    for (st,name),e,walking in SIM[min(len(SIM)-1,int(round(t*30)))]:
        sx,sy,z=project(C,(e['x'],0,0))
        if not -W*.6<sx<W*1.6: continue
        fade=R.ease((t-e['born'])/.5); base=f'translate({sx:.2f} {sy:.2f}) scale({z:.5f})'
        if 'c' in e:
            c=e['c']; n=len(name); typ=c['type']
            g=character(typ,f's{st}{name}',c.get('mood','neutral'),c.get('left','down'),c.get('right','down'),R.jelly((t-1.0+n*.6)%3.0,n),
                        mouth=level(t) if e['talk'] else 0,blink=((t+n*1.7)%3.1)<.12,look=c.get('look',0),step=math.sin(t*11) if walking else 0)
            br=1+math.sin(t*3+n*1.7)*.008
            out.append((1,f'<g transform="{base}"><ellipse cy="4" rx="{BOUNDS[typ][2]*1.05:.0f}" ry="12" fill="#000" opacity=".3"/><g transform="scale(1 {br})">{g}</g></g>'))
        else:
            q=R.ease((t-e['swap'])/.6); layers=[(e['svg'],fade)]
            if e['old'] and q<1: layers=[(e['old'],1),(e['svg'],q)]
            for svg,a in layers:
                svg=svg.replace('scale(1)',f'scale({e["k"]:.3f})')
                out.append((0 if e.get('behind') else 2,f'<g transform="{base} translate(0 {e["y"]:.1f})" opacity="{a:.2f}">{svg}</g>'))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(g for _,g in sorted(out,key=lambda o:o[0]))}</svg>'
def draw_bg(pg,p,i,k):
    t=M.bg_time(p,i,k); pg.evaluate('o=>window.setFrame(o)',dict(cam=cam(t),cx=0,cy=0,vw=1,vh=1,t=t,objs=p['scenes'][i].get('objs',[]),g=state(t)))
    return pg.screenshot(type='jpeg',quality=93)
def check():
    bad=[]
    if M.FPS!=30 or M.BGFPS!=30: bad.append('fps is not 30')
    if K[0][0]>0 or K[-1][0]<P['scenes'][-1]['end']-.05: bad.append('camera keys do not cover the whole video')
    for n,(lo,hi,what) in enumerate([(6,8,'azimuth (orbit)'),(4,6,'visible height (wide vs close-up)')]):
        pass
    az=[k[4] for k in K]; vh=[k[3] for k in K]
    if max(az)-min(az)<30: bad.append('not enough orbit: azimuth range under 30 degrees')
    if max(vh)/min(vh)<2: bad.append('shot sizes too similar: need wide AND close-up')
    for sc in P['scenes']:
        f=next((c for c in sc.get('chars',[]) if c['id']==sc.get('focus')),None)
        if not f: continue
        for q in (.5,.9):
            t=sc['start']+q*(sc['end']-sc['start']); sx,sy,_=project(cam(t),(f['x'],460,0))
            if not (0<sx<W and 0<sy<H): bad.append(f't={t:.1f}s: head of {f["id"]} is out of frame')
    print('\n'.join(bad) or 'camera check OK'); return not bad
M.FPS=R.FPS=30; M.BGFPS=30; M.chars_svg=chars_svg; M.draw_bg=draw_bg
if sys.argv[2]=='check': sys.exit(0 if check() else 1)
M.main()
