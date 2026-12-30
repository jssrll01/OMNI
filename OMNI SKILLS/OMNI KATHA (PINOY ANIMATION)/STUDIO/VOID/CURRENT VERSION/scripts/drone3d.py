#!/usr/bin/env python3
"""Close-range cinematic drone camera over the 3D house_front world. python scripts/drone3d.py still|bg|chars|assemble"""
import math,os,sys,subprocess,threading,http.server,socketserver,functools,time
import numpy as np
sys.path.insert(0,''+os.path.dirname(os.path.abspath(__file__))+'')
import render as R
from characters import character,BOUNDS
from playwright.sync_api import sync_playwright

W,H=720,1280; FPS=30; BGFPS=30; DUR=15.0; FOV=36.0
FOC=(H/2)/math.tan(math.radians(FOV/2))
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=ROOT+'/out'; os.makedirs(OUT,exist_ok=True)
RW=int(os.environ.get('RW',540)); RH=int(round(RW*H/W))

# ---- camera keyframes: t, target x, target y, visible height at target plane (vh), azimuth deg, elevation deg
# ---- one shot per narration line, straight cuts. (t0,t1, start, end) ; each = (target x, target y, vh, azimuth deg, elevation deg)
SHOTS=[(0,3,   (-130,200,520, 30,4),  (-130,200,460,  8,6)),     # 1 hook: Bunso mcu, orbit + push-in
       (3,6,   ( -75,200,640,-30,6),  ( -75,205,590, -6,4)),     # 2 two-shot, orbit other way
       (6,9,   (-170,160,470, 10,2),  (-175,155,400, 38,-3)),    # 3 box clue, close, fast orbit
       (9,12,  (-160,175,420,-36,0),  (-150,185,520,-10,6)),     # 4 reveal, pull back + crane
       (12,15, ( -40,220,700,-28,8),  ( -30,225,780, 22,10))]    # 5 twist, group, orbit
def cam_at(t):
    sh=next((x for x in SHOTS if t<x[1]),SHOTS[-1]); u=max(0,min(1,(t-sh[0])/(sh[1]-sh[0])))
    ue=0.6*u+0.4*(u*u*(3-2*u))                                   # mostly constant speed, soft ends
    tx,ty,vh,az,el=[sh[2][i]+(sh[3][i]-sh[2][i])*ue for i in range(5)]
    tx+=5*math.sin(t*1.1); ty+=4*math.sin(t*0.8+1); az+=1.2*math.sin(t*0.9+2); vh*=1+0.01*math.sin(t*0.7)
    D=(vh/2)/math.tan(math.radians(FOV/2)); a=math.radians(az); e=math.radians(el)
    pos=(tx+D*math.sin(a)*math.cos(e), ty+D*math.sin(e), D*math.cos(a)*math.cos(e))
    return dict(pos=pos,look=(tx,ty,0.0))
def project(c,p):
    P=np.array(c['pos']);Lk=np.array(c['look']);f=Lk-P;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    v=np.array(p)-P; zc=v@f
    return W/2+(v@r)/zc*FOC, H/2-(v@u)/zc*FOC, FOC/zc

# ---- story cast timeline (world x, mood, arms)
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def seg(t,a,b,x0,x1): return x0+(x1-x0)*ease((t-a)/(b-a))
def cast(t):
    out=[]
    # Bunso (boy)
    mood='worried' if t<3 else 'suspicious' if t<6 else 'worried' if t<9.4 else 'shocked' if t<10.8 else 'laugh'
    left='point' if 6.3<=t<8.8 else ('up' if t>=11.3 else 'down')
    out.append(dict(type='boy',x=-145,mood=mood,left=left,right='chest' if t<6 else 'down',look=-1 if t<12 else 0,walk=False))
    # Nanay walks in from the right during the first suspicious beat
    nx=(300 if t<3.0 else -10)
    nm='worried' if t<9.4 else 'shocked' if t<10.9 else 'happy'
    out.append(dict(type='mother',x=nx,mood=nm,left='down',right='chest' if t>=4.2 else 'down',look=-1,walk=False))
    # Tatay steps in for the twist
    tx_=seg(t,12.0,13.5,330,125)
    out.append(dict(type='father',x=tx_,mood='happy',left='down',right='up' if t>=13.6 else 'down',look=-1,walk=12.0<t<13.5))
    return out
def box_state(t): return 'closed' if t<6 else 'glow' if t<9.0 else 'cake'

def chars_svg(t):
    c=cam_at(t); svg=''; items=[]
    for n,ch in enumerate(cast(t)):
        sx,sy,s=project(c,(ch['x'],0,0)); items.append((s,n,ch,sx,sy))
    for s,n,ch,sx,sy in sorted(items,key=lambda a:a[0]):      # far to near
        ph=n*1.7; head=R.jelly((t-1.0)%3.0,n)
        g=character(ch['type'],f'c{n}',ch['mood'],ch['left'],ch['right'],head,mouth=0,blink=((t+ph)%3.1)<0.12,
                    look=ch['look'],step=math.sin(t*11) if ch['walk'] else 0)
        br=1+math.sin(t*3+ph)*0.008
        svg+=(f'<g transform="translate({sx:.2f} {sy:.2f}) scale({s:.5f})"><ellipse cx="0" cy="4" rx="{BOUNDS[ch["type"]][2]*1.05:.1f}" ry="12" fill="#000" opacity=".30"/>'
              f'<g transform="scale(1 {br})">{g}</g></g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{svg}</svg>'

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
def serve():
    srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); srv.daemon_threads=True
    threading.Thread(target=srv.serve_forever,daemon=True).start(); return srv
def open_page(pw,port):
    b=pw.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-gl=angle'])
    pg=b.new_page(viewport={'width':RW,'height':RH}); pg.on('pageerror',lambda e:print('PAGE ERROR',e))
    pg.goto(f"http://127.0.0.1:{port}/scripts/bg3d.html?w={RW}&h={RH}&rw={RW}&aa=1&world=house_front&time=night")
    pg.wait_for_function('window.ready===true',timeout=120000); return b,pg
def draw_bg(pg,t):
    pg.evaluate('o=>window.setFrame(o)',dict(cam=cam_at(t),t=t,objs=[dict(type='box',x=-230,state=box_state(t))],cx=0,cy=0,vw=1,vh=1))
    return pg.screenshot(type='jpeg',quality=95)

def main():
    mode=sys.argv[1]; t0=time.time(); BUD=float(os.environ.get('BUDGET',230))
    if mode=='still':
        T=float(os.environ.get('T','1')); srv=serve()
        with sync_playwright() as pw:
            b,pg=open_page(pw,srv.server_address[1]); open(OUT+'/still_bg.jpg','wb').write(draw_bg(pg,T)); b.close()
            b=pw.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H}); pg.set_content('<body style="margin:0;background:transparent"></body>')
            pg.evaluate('s=>{document.body.innerHTML=s}',chars_svg(T)); open(OUT+'/still_chars.png','wb').write(pg.screenshot(type='png',omit_background=True)); b.close()
        subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',OUT+'/still_bg.jpg','-i',OUT+'/still_chars.png','-filter_complex',f'[0:v]scale={W}:{H}:flags=lanczos,format=rgba[b];[1:v]format=rgba[c];[b][c]overlay=format=auto',
            '-frames:v','1',OUT+f'/still_{T:05.2f}.png']); print('still',T,round(time.time()-t0,1),'s')
    elif mode=='bg':
        os.makedirs(OUT+'/bg',exist_ok=True); srv=serve(); N=int(DUR*BGFPS)+1; done=0
        with sync_playwright() as pw:
            b,pg=open_page(pw,srv.server_address[1])
            for k in range(N):
                f=OUT+f'/bg/b{k:04d}.jpg'
                if os.path.exists(f): continue
                if time.time()-t0>BUD: print(f'budget reached, run again. this run {done}; have {len(os.listdir(OUT+"/bg"))}/{N}'); b.close(); return
                open(f,'wb').write(draw_bg(pg,k/BGFPS)); done+=1
            print('bg complete',N,'this run',done,round(time.time()-t0),'s'); b.close()
    elif mode=='chars':
        os.makedirs(OUT+'/chars',exist_ok=True); N=int(DUR*FPS); done=0
        with sync_playwright() as pw:
            b=pw.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H}); pg.set_content('<body style="margin:0;background:transparent"></body>')
            for n in range(N):
                f=OUT+f'/chars/c{n+1:04d}.png'
                if os.path.exists(f): continue
                if time.time()-t0>BUD: print(f'budget reached, run again. this run {done}'); b.close(); return
                pg.evaluate('s=>{document.body.innerHTML=s}',chars_svg(n/FPS)); open(f,'wb').write(pg.screenshot(type='png',omit_background=True)); done+=1
            print('chars complete; this run',done,round(time.time()-t0),'s'); b.close()
    elif mode=='assemble':
        subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i',f'anullsrc=r=44100:cl=stereo','-t',str(DUR),OUT+'/silent.mp3'])
        subprocess.check_call(['ffmpeg','-y','-loglevel','error','-framerate',str(BGFPS),'-i',OUT+'/bg/b%04d.jpg','-framerate',str(FPS),'-i',OUT+'/chars/c%04d.png','-i',OUT+'/silent.mp3',
          '-filter_complex',f'[0:v]scale={W}:{H}:flags=lanczos,format=rgba[b];[1:v]format=rgba[c];[b][c]overlay=format=auto,format=yuv420p[v]',
          '-map','[v]','-map','2:a','-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-b:a','128k','-t',str(DUR),OUT+'/kahon_drone.mp4']); print('assembled')
if __name__=='__main__': main()
