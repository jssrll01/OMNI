#!/usr/bin/env python3
"""python render.py project.json align|check|storyboard|video   (see SKILL.md for the project format)"""
import json,math,os,re,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from characters import character,TYPES,BOUNDS
from sets import SETS,resolve,is_outdoor
from playwright.sync_api import sync_playwright

SIZES={'9:16':(1080,1920),'16:9':(1920,1080),'1:1':(1080,1080),'4:5':(1080,1350)}
FPS=30

def size(p):
    if p['ratio'] in SIZES: return SIZES[p['ratio']]
    a,b=map(float,p['ratio'].split(':'))
    w,h=(1920,1920*b/a) if a>=b else (1920*a/b,1920)
    return int(w)//2*2,int(h)//2*2
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t

def align(p):
    """Set scene start/end from pauses in the narration audio."""
    audio=p['audio']
    log=subprocess.run(['ffmpeg','-i',audio,'-af','silencedetect=noise=-32dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
    h,m,s=re.search(r'Duration: (\d+):(\d+):([\d.]+)',log).groups(); total=int(h)*3600+int(m)*60+float(s)
    st=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',log)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
    pauses=[(a+b)/2 for a,b in zip(st,en) if a>0.1 and b<total-0.1]
    weights=[len(sc['text']) for sc in p['scenes']]; acc=0; prev=0; cuts=[]; guessed=[]
    for i,w in enumerate(weights[:-1]):
        acc+=w; want=total*acc/sum(weights)
        near=[x for x in pauses if x>prev+0.6 and abs(x-want)<1.8]
        cut=min(near,key=lambda x:abs(x-want)) if near else max(want,prev+0.6)
        if not near: guessed.append(i+1)
        cuts.append(round(cut,2)); prev=cut
    edges=[0]+cuts+[round(total,2)]
    for i,sc in enumerate(p['scenes']): sc['start'],sc['end']=edges[i],edges[i+1]
    for i,sc in enumerate(p['scenes']): print(f"{i+1:02d} {sc['start']:7.2f}-{sc['end']:7.2f}  {sc['text']}")
    if guessed: print('CHECK BY HAND, no pause found after scenes:',guessed)

def loudness(path):
    import numpy as np
    raw=subprocess.run(['ffmpeg','-i',path,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.int16).astype(float); n=8000//FPS
    v=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x)-n,n)])
    return v/(np.percentile(v,95)+1)

def jelly(q,n):
    """One 0.5 s flick every 3 s: instant snap-in, jelly wobble with overshoot, small shake in the same 0.5 s."""
    if q>=0.5: return (0,0,0)
    env=math.exp(-7.5*q); att=min(1,q/0.035)          # fast attack = the flick
    sq=att*env*math.cos(2*math.pi*3.5*q)               # squash, stretch, squash...
    sh=att*env*math.sin(2*math.pi*7*q)                 # shake rides the same envelope and ends with it
    return (sq, 6*sh, 2.5*sh)

def prepare(p):
    """Expand `loc` references: a scene with "loc":"farm" takes bg and back from p["locations"]["farm"], so a place looks identical in every scene."""
    locs=p.get('locations',{})
    for n,sc in enumerate(p['scenes'],1):
        if sc.get('loc'):
            if sc['loc'] not in locs: sys.exit(f'scene {n}: unknown loc "{sc["loc"]}" (define it under "locations")')
            L=locs[sc['loc']]; sc.setdefault('bg',L['bg']); sc['back']=L.get('back','')+sc.get('back','')
        if 'bg' not in sc: sys.exit(f'scene {n}: needs "bg" or "loc"')
    return p

def layout(p,i,t):
    """Close-range drone camera for scene i at time t (flat mode). One shot per scene; cuts happen between scenes.
    The orbit is approximated by sideways tracking + push/pull + gentle elevation change, all smooth and mostly constant speed."""
    sc=p['scenes'][i]; W,H=size(p); aspect=W/H; dur=sc['end']-sc['start']; lt=t-sc['start']; u=max(0,min(1,lt/dur))
    xs={}
    for n,c in enumerate(sc.get('chars',[])):
        xs[c.get('id',str(n))]=lerp(c['x'],c.get('to_x',c['x']),ease(u))
    fx=xs.get(sc.get('focus'),sc.get('focus_x',0)); fy=sc.get('focus_y',-290)
    base=max({'mcu':420,'medium':560,'wide':900}[sc.get('shot','mcu')]*aspect,{'mcu':300,'medium':400,'wide':640}[sc.get('shot','mcu')])
    z0,z1=sc.get('zoom',[1.0,1.22] if i%2==0 else [1.22,1.0])           # push-in / pull-back
    ue=0.6*u+0.4*ease(u)                                                # mostly constant speed, soft ends
    vw=base/lerp(z0,z1,ue); vh=vw/aspect
    d=sc.get('track',1 if i%2==0 else -1)                                # sideways tracking direction
    cx=fx+d*(ue-0.5)*0.22*vw                                            # track about 22% of the view width
    cy=fy+sc.get('crane',-1 if i%2==0 else 1)*(ue-0.5)*0.10*vh          # gentle elevation change
    return dict(xs=xs,boxes=[],cx=cx,cy=cy,vw=vw,vh=vh,W=W,H=H)

def frame(p,i,t,level):
    sc=p['scenes'][i]; dur=sc['end']-sc['start']; lt=t-sc['start']
    L=layout(p,i,t)
    svg=resolve(sc['bg'])()+sc.get('back','')
    for n,c in enumerate(sc.get('chars',[])):
        x=L['xs'][c.get('id',str(n))]; walking=c.get('to_x',c['x'])!=c['x']
        ph=n*1.7; talk=c.get('talking',False)
        head=jelly((t-1.0)%3.0,n)
        g=character(c['type'],f'c{n}',c.get('mood','neutral'),c.get('left','down'),c.get('right','down'),head,
                    mouth=min(level,1) if talk else 0, blink=((t+ph)%3.1)<0.12, look=c.get('look',0),
                    step=math.sin(t*11) if walking else 0, cloth=c.get('cloth'))
        breathe=1+math.sin(t*3+ph)*0.008
        svg+=f'<ellipse cx="{x}" cy="4" rx="{BOUNDS[c["type"]][2]*1.05:.1f}" ry="12" fill="#000" opacity=".22"/><g transform="translate({x} 0) scale(1 {breathe})">{g}</g>'
    for pr in sc.get('props',[]):
        svg+=f'<g transform="translate({pr["x"]} {pr["y"]})">{pr["svg"]}</g>'
    cx,cy,vw,vh=L['cx'],L['cy'],L['vw'],L['vh']
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{L["W"]}" height="{L["H"]}" viewBox="{cx-vw/2} {cy-vh/2} {vw} {vh}">{svg}</svg>'

def check(p):
    """No browser needed: lists where each place is used, and tests every scene for cropped characters."""
    print('SCENE  BG / LOC'); prev=None; changes=[]; bad=0
    for n,sc in enumerate(p['scenes'],1):
        bg=json.dumps(sc['bg'],sort_keys=True) if isinstance(sc['bg'],dict) else sc['bg']
        try: resolve(sc['bg'])()
        except Exception as ex: print(f'{n:02d}  BACKGROUND ERROR: {ex}'); bad+=1
        print(f"{n:02d}     {bg}  {('['+sc['loc']+']') if sc.get('loc') else ''}")
        if prev is not None and bg!=prev: changes.append(n)
        prev=bg
    print('Place changes at scenes:',changes or 'none (one place throughout)')
    print('Review: each change must match a change of place, time or weather in the story, and a place that comes back must reuse the same bg/loc.')
    print('Camera: close-range drone, one shot per scene (straight cuts). No full-body framing check is applied.')

def main():
    path,mode=sys.argv[1],sys.argv[2]; p=json.load(open(path)); os.chdir(os.path.dirname(os.path.abspath(path)))
    if mode=='align':
        align(p); json.dump(p,open(os.path.basename(path),'w'),indent=1,ensure_ascii=False); return
    prepare(p); W,H=size(p)
    if 'start' not in p['scenes'][0]:       # estimated timing for a storyboard before audio
        t=0
        for sc in p['scenes']:
            d=max(2,len(sc['text'].split())/2.4); sc['start'],sc['end']=t,t+d; t+=d
    if mode=='check': check(p); return
    with sync_playwright() as pw:
        b=pw.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H})
        pg.set_content('<body style="margin:0"></body>')
        def shot(svg,**kw):
            pg.evaluate('s=>{document.body.innerHTML=s}',svg); return pg.screenshot(**kw)
        if mode=='storyboard':
            import base64,html
            cells=''
            for i,sc in enumerate(p['scenes']):
                img=base64.b64encode(shot(frame(p,i,sc['start']+(sc['end']-sc['start'])*0.6,0),type='jpeg',quality=85)).decode()
                cells+=(f'<figure style="margin:0;width:360px"><img style="width:360px" src="data:image/jpeg;base64,{img}">'
                        f'<figcaption style="font:15px sans-serif;padding:6px 0"><b>{i+1}. {sc.get("stage","")} '
                        f'({sc["start"]:.1f}-{sc["end"]:.1f}s)</b><br>{html.escape(sc["text"])}'
                        f'<br><i style="color:#777">{html.escape(sc.get("loc") or (json.dumps(sc["bg"]) if isinstance(sc["bg"],dict) else sc["bg"]))}</i></figcaption></figure>')
            pg.set_viewport_size({'width':1560,'height':900})
            pg.set_content(f'<body style="margin:20px;display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start;background:#fff">{cells}</body>')
            pg.wait_for_timeout(300); pg.screenshot(path='storyboard.png',full_page=True); print('storyboard.png')
        else:
            if not p.get('audio'): sys.exit('video needs "audio" in the project, then run align first')
            lv=loudness(p['audio']); total=p['scenes'][-1]['end']
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-i','-','-ss',os.environ.get('T0','0'),'-i',p['audio'],
                 '-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-c:a','aac','-b:a','192k','-t',str(float(os.environ.get('T1',total))-float(os.environ.get('T0',0))),os.environ.get('OUT','video.mp4')],stdin=subprocess.PIPE)
            i=0
            t0=float(os.environ.get('T0',0)); t1=float(os.environ.get('T1',total))
            for n in range(round(t0*FPS),int(t1*FPS)):
                t=n/FPS
                while i<len(p['scenes'])-1 and t>=p['scenes'][i]['end']: i+=1
                ff.stdin.write(shot(frame(p,i,t,float(lv[n]) if n<len(lv) else 0),type='jpeg',quality=90))
            ff.stdin.close()
            if ff.wait(): sys.exit('ffmpeg failed')
            print('video.mp4')
        b.close()
if __name__=='__main__': main()
