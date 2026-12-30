"""Pamilya character style for the mystery animation (flat cartoon, thick outline, big round head, no neck).
Cast: father (Tatay), mother (Nanay), lola, boy (anak), girl (anak na babae), teen (older girl, ponytail), karibal (cocky man).
All shapes, faces and colours come from pamilya_style.py. Ground line is y=0, an adult is about 450 units tall.
Do not redesign: see STYLE.md and assets/character_sheet.png."""
from pamilya_style import DEFS, draw, KINDS

# helpers used by sets.py (backgrounds): outline colour and tiny SVG builders
O='#1a0608'
def P(d,fill='none',s=O,w=5):
    return f'<path d="{d}" fill="{fill}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def C(x,y,r,fill,s='none',w=0): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{s}" stroke-width="{w}"/>'
def E(x,y,rx,ry,fill,extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" {extra}/>'

# project type -> (scale, kind in pamilya_style)
TYPES={'father':(0.78,'tatay2'),'mother':(0.74,'nanay2'),'lola':(0.70,'lola2'),
       'lolo':(0.74,'lolo2'),'boy':(0.68,'anak'),'girl':(0.66,'anak_b'),'teen':(0.84,'teen2'),'karibal':(0.78,'karibal')}
# kind -> highest point of the figure in local units (hair, bun or quiff included)
_TOP={'lolo2':585,'tatay2':585,'nanay2':645,'lola2':645,'anak':520,'anak_b':485,'teen2':485,'karibal':645}
# framing box used by render.py: type -> (half width incl. outstretched arm, height incl. hair, shadow radius)
BOUNDS={t:(max(190*s,100),_TOP[k]*s+10,80*s) for t,(s,k) in TYPES.items()}

def character(kind,uid,mood='neutral',left='down',right='down',head=(0,0,0),mouth=0,blink=False,look=0,step=0,cloth=None):
    """head=(squeeze, shake_x, shake_deg) from jelly() in render.py. Returns SVG with feet on y=0."""
    scale,k=TYPES[kind]
    g=draw(k,0,0,scale,mood,left,right,step=step,head=head,look=look,blink=blink,mouth=mouth,
           cloth=(cloth[0] if cloth else None),shadow=False)
    return f'<defs>{DEFS}</defs>{g}'
