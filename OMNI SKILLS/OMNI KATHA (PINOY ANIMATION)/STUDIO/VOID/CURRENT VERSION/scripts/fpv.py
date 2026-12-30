#!/usr/bin/env python3
"""FPV drone camera renderer, 30 fps (background AND characters).  python scripts/fpv.py project.json check|still|bg|chars|assemble
project.json adds to the usual fields:
  "camera": [[t, target_x, target_y, visible_height, azimuth_deg, elevation_deg], ...]   one uninterrupted flight
  "fx":     {"mulch":[t0,t1], "wilt":[t0,t1], "water":[t0,t1], "water_x":343}             gulayan world only, all optional
  each scene: "start","end","focus", "chars":[{id,type,x,mood,left,right,look,talking,hold:"can",
              "changes":[[t,{"mood":..,"left":..,"right":..}]]}]  (x is the fixed world position; list every character in every scene)
Same env vars as render3d.py (T, OUT, RW, BUDGET). bg/chars are resumable; delete bg3d/ and chars3d/ after any change."""
import sys,json,math,subprocess,numpy as np
import render as R, render3d as M
from characters import character,BOUNDS
P=json.load(open(sys.argv[1])); K=P['camera']; W,H=R.size(P); TAN=math.tan(math.radians(18)); FOC=(H/2)/TAN
AUDIO=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(sys.argv[1])),P['audio'])
def cam(t):
    t=max(K[0][0],min(K[-1][0],t)); k=next((n for n in range(len(K)-1) if t<=K[n+1][0]),len(K)-2); a,b=K[k],K[k+1]
    h=b[0]-a[0]; u=(t-a[0])/h
    def v(j):
        def m(n): return 0 if n<=0 or n>=len(K)-1 else (K[n+1][j]-K[n-1][j])/(K[n+1][0]-K[n-1][0])*0.8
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
def state(t):
    fx=P.get('fx',{})
    def ramp(k):
        if k not in fx: return 0
        a,b=fx[k]; return max(0,min(1,(t-a)/(b-a)))
    w=fx.get('water'); return dict(mulch=ramp('mulch'),wilt=ramp('wilt'),water=bool(w and w[0]<t<w[1]),wx=fx.get('water_x',343))
CAN="<g transform='translate(88,-215) rotate(22)'><rect x='-26' y='-20' width='52' height='42' rx='8' fill='#5b86b5' stroke='#1a0608' stroke-width='6'/><path d='M24 4 L66 -18' stroke='#5b86b5' stroke-width='11'/><path d='M-20 -20 q20 -28 40 0' stroke='#1a0608' stroke-width='7' fill='none'/></g>"
def chars_svg(p,i,t,tc):
    C=cam(t); items=[]
    for n,c in enumerate(p['scenes'][i].get('chars',[])):
        c=dict(c)
        for at,ch in c.get('changes',[]):
            if t>=at: c.update(ch)
        g=character(c['type'],f'c{n}',c.get('mood','neutral'),c.get('left','down'),c.get('right','down'),R.jelly((t-1.0+n*.6)%3.0,n),
                    mouth=level(t) if c.get('talking') else 0,blink=((t+n*1.7)%3.1)<.12,look=c.get('look',0),step=0,cloth=c.get('cloth'))
        br=1+math.sin(t*3+n*1.7)*.008; sx,sy,s=project(C,(c['x'],0,0))
        items.append((s,f'<g transform="translate({sx:.2f} {sy:.2f}) scale({s:.5f})"><ellipse cx="0" cy="4" rx="{BOUNDS[c["type"]][2]*1.05:.0f}" ry="12" fill="#000" opacity=".3"/><g transform="scale(1 {br})">{g}</g>{CAN if c.get("hold")=="can" else ""}</g>'))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(g for _,g in sorted(items,key=lambda a:a[0]))}</svg>'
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
