#!/usr/bin/env python3
"""3D world mode.   python scripts/render3d.py project.json bg|chars|assemble|still

The background is a real 3D world (scripts/bg3d.html, three.js, cartoon toon-shaded: flat colours, detailed props).
The flat Pamilya characters are drawn as a transparent SVG overlay on the z=0 plane of that world. The 3D camera sits exactly
where the flat SVG camera was, so the characters stay locked to the 3D ground while the camera pans and zooms with real parallax.

  bg        3D background frames, 720 wide, 15 fps per scene -> bg3d/   (resumable: run again until it says complete)
  chars     transparent character frames, full size, 30 fps -> chars3d/ (resumable)
  assemble  ffmpeg: upscale background + overlay characters + audio -> OUT (default video3d.mp4)
  still     one composited frame at T seconds -> OUT (default still.png), for a quick look

Env: BUDGET=seconds per run (default 220, so one run fits in a 300 s tool call), T=, OUT=, RW=render width (default 720), AA=0 for no antialiasing.
Project additions (everything else as in SKILL.md; scenes need no `bg`):
  "world3d": {"place": "house_front", "time": "night"}     places: house_front   times: day, dusk, night
  scene "objs": [{"type":"box","x":-230,"state":"closed|glow|cake"}]   3D props (SVG `props` and `back` are ignored in 3D mode)
Semi-realistic rendering is NOT part of this mode yet."""
import json,math,os,subprocess,sys,threading,http.server,socketserver,functools,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import render as R
from characters import character,BOUNDS
from playwright.sync_api import sync_playwright

FPS=R.FPS; BGFPS=15; BGW=int(os.environ.get('RW',720))
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def scene_at(p,t):
    i=0
    while i<len(p['scenes'])-1 and t>=p['scenes'][i]['end']: i+=1
    return i
def bg_index(p):
    base=[];tot=0;cnt=[]
    for sc in p['scenes']:
        n=int(math.ceil((sc['end']-sc['start'])*BGFPS-1e-6)); base.append(tot); cnt.append(n); tot+=n
    return base,cnt,tot
def bg_time(p,i,k): return p['scenes'][i]['start']+k/BGFPS
def map30(p,n):
    t=n/FPS; i=scene_at(p,t); base,cnt,_=bg_index(p); k=min(cnt[i]-1,int((t-p['scenes'][i]['start'])*BGFPS+1e-6))
    return i,k,base[i]+k

def chars_svg(p,i,t,tc):
    """characters animate at time t; the camera (viewBox) is the one the 3D frame was rendered with (time tc)"""
    sc=p['scenes'][i]; Lt=R.layout(p,i,t); L=R.layout(p,i,tc); svg=''
    for n,c in enumerate(sc.get('chars',[])):
        x=Lt['xs'][c.get('id',str(n))]; walking=c.get('to_x',c['x'])!=c['x']
        ph=n*1.7; head=R.jelly((t-1.0)%3.0,n)
        g=character(c['type'],f'c{n}',c.get('mood','neutral'),c.get('left','down'),c.get('right','down'),head,
                    mouth=0,blink=((t+ph)%3.1)<0.12,look=c.get('look',0),step=math.sin(t*11) if walking else 0,cloth=c.get('cloth'))
        breathe=1+math.sin(t*3+ph)*0.008
        svg+=f'<ellipse cx="{x}" cy="4" rx="{BOUNDS[c["type"]][2]*1.05:.1f}" ry="12" fill="#000" opacity=".30"/><g transform="translate({x} 0) scale(1 {breathe})">{g}</g>'
    cx,cy,vw,vh=L['cx'],L['cy'],L['vw'],L['vh']
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{L["W"]}" height="{L["H"]}" viewBox="{cx-vw/2} {cy-vh/2} {vw} {vh}">{svg}</svg>'

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
def serve():
    srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); srv.daemon_threads=True
    threading.Thread(target=srv.serve_forever,daemon=True).start(); return srv

def open_page(pw,p,port):
    w3=p.get('world3d',{}); bw=BGW; bh=int(round(bw*size_hw(p)))
    b=pw.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-gl=angle'])
    pg=b.new_page(viewport={'width':bw,'height':bh}); pg.on('pageerror',lambda e:print('PAGE ERROR',e))
    pg.on('console',lambda m:print('console',m.text) if m.type=='error' else None)
    pg.goto(f"http://127.0.0.1:{port}/scripts/bg3d.html?w={bw}&h={bh}&rw={bw}&aa={os.environ.get('AA',1)}&world={w3.get('place','house_front')}&time={w3.get('time','night')}")
    pg.wait_for_function('window.ready===true',timeout=120000); return b,pg
def size_hw(p): W,H=R.size(p); return H/W

def draw_bg(pg,p,i,k):
    tc=bg_time(p,i,k); L=R.layout(p,i,tc); sc=p['scenes'][i]
    pg.evaluate('o=>window.setFrame(o)',dict(cx=L['cx'],cy=L['cy'],vw=L['vw'],vh=L['vh'],t=tc,objs=sc.get('objs',[])))
    return pg.screenshot(type='jpeg',quality=95)

def prep(path):
    p=json.load(open(path)); t=p.get('world3d',{}).get('time','night')
    for sc in p['scenes']: sc.setdefault('bg',f"house_front_{t}")      # the flat layout needs an outdoor bg name; the 3D world replaces it
    return R.prepare(p)

def main():
    path,mode=sys.argv[1],sys.argv[2]; p=prep(path); os.chdir(os.path.dirname(os.path.abspath(path)))
    W,H=R.size(p); total=p['scenes'][-1]['end']; N=int(round(total*FPS)); base,cnt,NB=bg_index(p)
    t0=time.time(); BUD=float(os.environ.get('BUDGET',220))
    if mode=='bg':
        os.makedirs('bg3d',exist_ok=True); srv=serve(); port=srv.server_address[1]
        with sync_playwright() as pw:
            b,pg=open_page(pw,p,port); done=0
            for i in range(len(p['scenes'])):
                for k in range(cnt[i]):
                    f=f'bg3d/b{base[i]+k:04d}.jpg'
                    if os.path.exists(f): continue
                    if time.time()-t0>BUD: print(f'budget reached, run again. frames this run: {done}; have {len(os.listdir("bg3d"))}/{NB}'); b.close(); return
                    open(f,'wb').write(draw_bg(pg,p,i,k)); done+=1
            print('bg complete',NB,'frames; this run',done,'in',round(time.time()-t0),'s'); b.close()
    elif mode in('chars','still'):
        if mode=='still':
            T=float(os.environ.get('T','1')); i=scene_at(p,T); k=min(cnt[i]-1,int((T-p['scenes'][i]['start'])*BGFPS+1e-6)); srv=serve()
            with sync_playwright() as pw:
                b,pg=open_page(pw,p,srv.server_address[1]); open('still_bg.jpg','wb').write(draw_bg(pg,p,i,k)); b.close()
            frames=[(T,'still_chars.png')]
        else:
            os.makedirs('chars3d',exist_ok=True); frames=[(n/FPS,f'chars3d/c{n+1:04d}.png') for n in range(N)]
        with sync_playwright() as pw:
            b=pw.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H}); pg.set_content('<body style="margin:0;background:transparent"></body>'); done=0
            for t,f in frames:
                if os.path.exists(f) and mode=='chars': continue
                if time.time()-t0>BUD: print(f'budget reached, run again. frames this run: {done}'); b.close(); return
                i=scene_at(p,t); _,k,_=map30(p,int(round(t*FPS))); svg=chars_svg(p,i,t,bg_time(p,i,k))
                pg.evaluate('s=>{document.body.innerHTML=s}',svg); png=pg.screenshot(type='png',omit_background=True); open(f,'wb').write(png); done+=1
            b.close()
        if mode=='still':
            out=os.environ.get('OUT','still.png')
            subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i','still_bg.jpg','-i','still_chars.png','-filter_complex',f'[0:v]scale={W}:{H}:flags=lanczos,format=rgba[b];[1:v]format=rgba[c];[b][c]overlay=format=auto','-frames:v','1',out]); print(out)
        else: print('chars complete; this run',done,'in',round(time.time()-t0),'s')
    elif mode=='assemble':
        os.makedirs('seq3d',exist_ok=True)
        for n in range(N):
            i,k,idx=map30(p,n); d=f'seq3d/b{n+1:04d}.jpg'
            if os.path.lexists(d): os.remove(d)
            os.symlink(os.path.abspath(f'bg3d/b{idx:04d}.jpg'),d)
        out=os.environ.get('OUT','video3d.mp4')
        subprocess.check_call(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i','seq3d/b%04d.jpg','-framerate',str(FPS),'-i','chars3d/c%04d.png','-i',p['audio'],
          '-filter_complex',f'[0:v]scale={W}:{H}:flags=lanczos,format=rgba[b];[1:v]format=rgba[c];[b][c]overlay=format=auto,format=yuv420p[v]',
          '-map','[v]','-map','2:a','-c:v','libx264','-crf','17','-c:a','aac','-b:a','192k','-t',str(total),out]); print(out)
    else: sys.exit('mode: bg | chars | assemble | still')
if __name__=='__main__': main()
