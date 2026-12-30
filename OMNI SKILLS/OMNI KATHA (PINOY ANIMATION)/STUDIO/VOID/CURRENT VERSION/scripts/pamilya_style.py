"""Pamilya character style: SVG character generator.

Style: thick smooth black outline, big round head (no neck, no ears), straight-sided bean body that is a bit
wider at the bottom with a smooth round bottom, thin black stick arms and legs, round dark hands, small coral
feet, flat warm-brown skin, solid dark hair, simple faces.

Local units: origin = ground point under the body centre, +y is down, the father is about 580 tall.
draw(kind, x, y, scale, mood, left, right, flip) returns an SVG <g>. Put DEFS inside the <defs> of your SVG.
kinds: father, mayabang, mother, boy_stripe, boy_red, kid
moods: laugh, happy, neutral, shocked, worried, suspicious (father also: angry, sad)
arm poses: down, out, up, hip, chest
"""
INK = "#1a0608"
LINE = "#1a0a08"
FOOT = "#f94338"
FOOTLINE = "#6a1c14"
HAND = "#22100c"
HAIR = "#2a100f"
OUT_W = 10.5   # head / body outline
LIMB_W = 7.5   # arms and legs

DEFS = '''
<filter id="wob" x="-5%" y="-5%" width="110%" height="110%">
 <feTurbulence type="fractalNoise" baseFrequency="0.010" numOctaves="1" seed="11" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="2.4"/>
</filter>
<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
'''

_n = [0]
def nid(p):
    _n[0] += 1
    return f"{p}{_n[0]}"

KINDS = {
    "father": dict(head=(6, -487, 97, 90), hair="father", skin="#9e4b23", fill="#fad59a",
                   body=dict(ht=62, hb=78, top=-442, bot=-194, ch=44, bf=0.86),
                   legs=dict(cx=-7.5, tx=27, bx=32), foot=(17, 9), shadow=80, sh=-356, arm=140),
    "tatay2": dict(head=(4, -487, 96, 90), hair="tatay2", skin="#8f4a26", fill="#4f8a6b",
                   body=dict(ht=62, hb=78, top=-442, bot=-194, ch=44, bf=0.86),
                   legs=dict(cx=-6, tx=27, bx=32), foot=(17, 9), shadow=80, sh=-356, arm=140),
    "anak": dict(head=(0, -396, 75, 75), hair="anak", skin="#9a4b24", fill="#f5b83d",
                 body=dict(ht=56, hb=70, top=-355, bot=-157, ch=36, bf=0.86),
                 legs=dict(cx=0, tx=21, bx=27), foot=(15, 8.5), shadow=62, sh=-286, arm=86),
    "anak_b": dict(head=(0, -396, 75, 75), hair="anak_b", skin="#9a4b24", fill="#8e6fd0",
                   body=dict(ht=54, hb=86, top=-355, bot=-150, ch=40, bf=0.86),
                   legs=dict(cx=0, tx=21, bx=27), foot=(15, 8.5), shadow=62, sh=-286, arm=86),
    "nanay2": dict(head=(6, -487, 96, 90), hair="nanay2", skin="#a65a2f", fill="#b8434f",
                   body=dict(ht=60, hb=84, top=-442, bot=-190, ch=44, bf=0.86),
                   legs=dict(cx=-3, tx=27, bx=32), foot=(17, 9), shadow=80, sh=-356, arm=140),
    "karibal": dict(head=(0, -487, 95, 88), hair="karibal", skin="#a85a2a", fill="#2f5fd0",
                    body=dict(ht=66, hb=80, top=-440, bot=-196, ch=44, bf=0.86),
                    legs=dict(cx=0, tx=27, bx=32), foot=(17, 9), shadow=80, sh=-356, arm=140),
    "lola2": dict(head=(6, -487, 96, 90), hair="lola2", skin="#a05a32", fill="#8a5a98",
                  body=dict(ht=60, hb=84, top=-442, bot=-190, ch=44, bf=0.86),
                  legs=dict(cx=-3, tx=27, bx=32), foot=(17, 9), shadow=80, sh=-356, arm=140),
    "teen2": dict(head=(0, -396, 75, 75), hair="teen2", skin="#9a4b24", fill="#e8709a",
                  body=dict(ht=54, hb=86, top=-355, bot=-150, ch=40, bf=0.86),
                  legs=dict(cx=0, tx=21, bx=27), foot=(15, 8.5), shadow=62, sh=-286, arm=86),
    "mayabang": dict(head=(0, -487, 95, 88), hair="pompadour", skin="#a85a2a", fill="#19b3a6",
                     body=dict(ht=66, hb=80, top=-440, bot=-196, ch=44, bf=0.86),
                     legs=dict(cx=0, tx=27, bx=32), foot=(17, 9), shadow=80, sh=-356, arm=140),
    "mother": dict(head=(-1, -380, 72, 72), hair="bob", skin="#ad5c2b", fill="#ee4a86",
                   body=dict(ht=50, hb=70, top=-350, bot=-2, ch=40, bf=0.88),
                   legs=None, foot=None, shadow=80, sh=-300, arm=110),
    "boy_stripe": dict(head=(-1, -394, 74, 74), hair="spiky", skin="#9a4b24", fill="#fff1de",
                       body=dict(ht=42, hb=53, top=-353, bot=-159, ch=35, bf=0.86),
                       legs=dict(cx=0, tx=21, bx=27), foot=(15, 8.5), shadow=60, sh=-282, arm=92),
    "boy_red": dict(head=(-1, -396, 75, 75), hair="bowl", skin="#9a4b24", fill="#e8211f",
                    body=dict(ht=56, hb=70, top=-355, bot=-157, ch=36, bf=0.86),
                    legs=dict(cx=0, tx=21, bx=27), foot=(15, 8.5), shadow=62, sh=-286, arm=86),
    "kid": dict(head=(0, -280, 56, 56), hair="bowl", skin="#9a4b24", fill="#f6e6c8",
                body=dict(ht=43, hb=54, top=-249, bot=-117, ch=24, bf=0.86),
                legs=dict(cx=0, tx=16, bx=19), foot=(13, 7.5), shadow=46, sh=-208, arm=62),
}

def limb(d):
    return f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="{LIMB_W}" stroke-linecap="round" stroke-linejoin="round"/>'

def hand(x, y, r=9.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{HAND}" stroke="{LINE}" stroke-width="3.5"/>'

def foot(x, y, rot, rx, ry):
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x:.1f} {y:.1f})" '
            f'fill="{FOOT}" stroke="{FOOTLINE}" stroke-width="1.6"/>')

def body_path(b):
    ht, hb, top, bot, ch, bf = b["ht"], b["hb"], b["top"], b["bot"], b["ch"], b["bf"]
    sy = bot - ch
    c1y = bot - ch * 0.38
    return (f"M{-ht} {top} L{ht} {top} L{hb} {sy} C{hb+1} {c1y:.1f} {hb*bf:.1f} {bot} 0 {bot} "
            f"C{-hb*bf:.1f} {bot} {-hb-1} {c1y:.1f} {-hb} {sy} Z")

def side_x(b, y):
    sy = b["bot"] - b["ch"]
    y = min(y, sy)
    return b["ht"] + (b["hb"] - b["ht"]) * (y - b["top"]) / (sy - b["top"])

def arm(k, pose, sign):
    b = k["body"]; y = k["sh"]; sd = side_x(b, y); L = k["arm"]
    x0 = sign * sd
    if pose == "hip":      # hand on the hip, elbow out (drawn on top of the body)
        ex, ey = sign * (sd + 0.62 * L), y + 0.42 * L
        hy = y + 0.78 * L; hx = sign * (side_x(b, hy) - 3)
        return limb(f"M{x0:.1f} {y:.1f} L{ex:.1f} {ey:.1f} L{hx:.1f} {hy:.1f}") + hand(hx, hy, 10)
    if pose == "chest":    # hand on the chest ("ako ito")
        ex, ey = sign * (sd + 0.28 * L), y + 0.58 * L
        hx, hy = sign * 16, y + 0.30 * L
        return limb(f"M{x0:.1f} {y:.1f} L{ex:.1f} {ey:.1f} L{hx:.1f} {hy:.1f}") + hand(hx, hy, 10)
    if pose == "point": pose = "out"
    if pose == "face":     # hand on the cheek / chin (drawn after the head)
        hcx, hcy, hrx, hry = k["head"]; hy = hcy + hry - 14; hx = sign * (hrx * 0.62)
        ex, ey = sign * (sd + 0.5 * L), y + 0.12 * L
        return limb(f"M{x0:.1f} {y:.1f} L{ex:.1f} {ey:.1f} L{hx:.1f} {hy:.1f}") + hand(hx, hy, 10)
    if pose == "out":
        x1, y1, cx, cy = sign * (sd + 0.85 * L), y + 0.33 * L, sign * (sd + 0.45 * L), y + 0.22 * L
    elif pose == "up":
        x1, y1, cx, cy = sign * (sd + 0.35 * L), y - 0.65 * L, sign * (sd + 0.50 * L), y - 0.1 * L
    else:
        x1, y1, cx, cy = sign * (sd + 10), y + L, sign * (sd + 26), y + 0.5 * L
    return limb(f"M{x0:.1f} {y:.1f} Q{cx:.1f} {cy:.1f} {x1:.1f} {y1:.1f}") + hand(x1, y1, 10 if k["arm"] > 100 else 8.5)

# ---------------- hair ----------------
def bowl(r, lift=0.22, slant=0.0):
    return (f'<path d="M{-r-8} {-r-8} H{r+8} V{-r*lift+slant:.1f} Q{r*0.55:.1f} {-r*0.42:.1f} {r*0.05:.1f} {-r*0.46+slant*0.2:.1f} '
            f'Q{-r*0.55:.1f} {-r*0.62:.1f} {-r-8} {-r*lift-slant:.1f} Z" fill="{HAIR}"/>')

FATHER_HAIR = (
    f'<path d="M-115 -123 L-115 10 L-88 10 Q-67 -15 -43 -31 L-35 -16 Q-15 -26 5 -24 Q37 -22 54 -13 Q76 -1 93 25 L127 25 L127 -123 Z" fill="{HAIR}"/>'
    '<path d="M-55 -55 Q-3 -75 63 -55" fill="none" stroke="#55292a" stroke-width="2.5" opacity="0.7" stroke-linecap="round"/>'
    '<path d="M-43 -41 Q5 -57 61 -38" fill="none" stroke="#4a2022" stroke-width="2.2" opacity="0.55" stroke-linecap="round"/>')
TATAY2_HAIR = (
    '<path d="M-115 -123 L-115 8 L-90 8 Q-86 -18 -68 -34 Q-30 -52 6 -47 Q48 -42 72 -28 Q86 -14 90 8 L127 8 L127 -123 Z" fill="#2b2326"/>'
    '<path d="M-115 -20 L-115 8 L-90 8 Q-88 -6 -84 -18 Z" fill="#a9a7ae"/>'
    '<path d="M127 -20 L127 8 L90 8 Q89 -6 84 -18 Z" fill="#a9a7ae"/>'
    '<path d="M-60 -52 Q-5 -72 60 -48" fill="none" stroke="#5a4a50" stroke-width="2.4" opacity="0.6" stroke-linecap="round"/>'
    '<path d="M-30 -40 L-12 -60" stroke="#a9a7ae" stroke-width="2.4" opacity="0.8" stroke-linecap="round"/>')
THIN_MUST = '<path d="M-31 50 Q-24 43 -7 45 Q9 43 19 50 Q11 55 -7 52 Q-24 55 -31 50 Z" fill="#120405"/>'
ANAK_HAIR = f'<path d="M-100 -100 L-100 -10 Q-82 -20 -64 -34 Q-32 -50 -8 -40 Q20 -56 52 -38 Q72 -28 82 -10 L100 -10 L100 -100 Z" fill="{HAIR}"/>'
ANAK_TUFT = f'<path d="M-14 -66 Q-20 -104 8 -116 Q4 -96 24 -68 Z" fill="{HAIR}" stroke="#1a0608" stroke-width="6" stroke-linejoin="round"/>'
def _anak_face(mood):
    if mood in ("angry", "sad"):
        s = _eyes("neutral", [(-26, 7), (26, 7)], 14, 5, 1.0)
        if mood == "angry":
            s += _bline(-44, -20, -14, -8, 5) + _bline(14, -8, 44, -20, 5)
            s += f'<path d="M-15 54 Q0 42 15 54" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
        else:
            s += _bline(-44, -8, -14, -20, 5) + _bline(14, -20, 44, -8, 5)
            s += f'<path d="M-14 54 Q0 44 14 54" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
            s += '<path d="M-40 26 Q-47 40 -40 47 Q-33 40 -40 26 Z" fill="#8fd0f2" stroke="#2a6a92" stroke-width="2.5"/>'
        return s
    return _kid_face("boy_red", mood)
ANAKB_HAIR = f'<path d="M-100 -100 L-100 0 Q-80 -10 -68 -30 Q0 -46 68 -30 Q80 -10 100 0 L100 -100 Z" fill="{HAIR}"/><path d="M-40 -42 Q0 -52 40 -42" fill="none" stroke="#5a2a28" stroke-width="2.4" opacity="0.6" stroke-linecap="round"/>'
_PIG = f'<path d="M-72 -26 Q-124 -22 -118 30 Q-114 62 -88 58 Q-98 28 -76 2 Z" fill="{HAIR}" stroke="#1a0608" stroke-width="6" stroke-linejoin="round"/><ellipse cx="-76" cy="-14" rx="10" ry="12" fill="#d24b5a" stroke="#1a0608" stroke-width="3.5"/>'
ANAKB_PIG = _PIG + f'<g transform="scale(-1,1)">{_PIG}</g>'
NANAY_HAIR = (f'<path d="M-120 -123 L-120 22 L-92 22 Q-88 -10 -70 -30 Q-30 -50 10 -44 Q52 -40 80 -10 Q88 6 92 22 L127 22 L127 -123 Z" fill="{HAIR}"/>'
              '<path d="M-60 -52 Q-5 -72 62 -46" fill="none" stroke="#5a2a28" stroke-width="2.4" opacity="0.6" stroke-linecap="round"/>'
              '<path d="M-30 -42 Q10 -62 58 -40" fill="none" stroke="#5a2a28" stroke-width="2.2" opacity="0.45" stroke-linecap="round"/>')
NANAY_BUN = f'<ellipse cx="8" cy="-112" rx="36" ry="32" fill="{HAIR}" stroke="#1a0608" stroke-width="7"/><path d="M-6 -122 Q10 -130 26 -120" fill="none" stroke="#5a2a28" stroke-width="3" opacity="0.6" stroke-linecap="round"/>'
NANAY_TIE = '<path d="M-24 -88 Q8 -78 40 -88" fill="none" stroke="#1a0608" stroke-width="14" stroke-linecap="round"/><path d="M-24 -88 Q8 -78 40 -88" fill="none" stroke="#d24b5a" stroke-width="7" stroke-linecap="round"/>'
KARIBAL_CAP = f'<path d="M-120 -120 H120 V12 L97 12 Q90 -28 62 -46 Q12 -62 -30 -52 Q-72 -42 -92 12 L-120 12 Z" fill="{HAIR}"/>'
KARIBAL_OUT = (f'<path d="M-90 -14 Q-118 -76 -66 -108 Q-32 -150 36 -132 Q6 -116 14 -112 Q78 -118 104 -66 Q100 -30 92 -14 Q84 -50 34 -66 Q-16 -76 -52 -58 Q-80 -44 -90 -14 Z" fill="{HAIR}"/>'
               f'<path d="M-90 -14 Q-118 -76 -66 -108 Q-32 -150 36 -132 Q6 -116 14 -112 Q78 -118 104 -66 Q100 -30 92 -14" fill="none" stroke="#1a0608" stroke-width="{OUT_W}" stroke-linecap="round" stroke-linejoin="round"/>'
               '<path d="M-52 -96 Q-10 -126 30 -112" fill="none" stroke="#6a4a50" stroke-width="5" opacity="0.55" stroke-linecap="round"/>')
LOLA_HAIR = (f'<path d="M-120 -123 L-120 22 L-92 22 Q-88 -10 -70 -30 Q-30 -50 10 -44 Q52 -40 80 -10 Q88 6 92 22 L127 22 L127 -123 Z" fill="#d8d4cc"/>'
             '<path d="M-60 -52 Q-5 -72 62 -46" fill="none" stroke="#8b5a3c" stroke-width="2.4" opacity="0.7" stroke-linecap="round"/>'
             '<path d="M-30 -42 Q10 -62 58 -40" fill="none" stroke="#8b5a3c" stroke-width="2.2" opacity="0.55" stroke-linecap="round"/>')
LOLA_BUN = '<ellipse cx="8" cy="-112" rx="36" ry="32" fill="#d8d4cc" stroke="#1a0608" stroke-width="7"/><path d="M-6 -122 Q10 -130 26 -120" fill="none" stroke="#8b5a3c" stroke-width="3" opacity="0.7" stroke-linecap="round"/>'
LOLA_TIE = '<path d="M-24 -88 Q8 -78 40 -88" fill="none" stroke="#1a0608" stroke-width="14" stroke-linecap="round"/><path d="M-24 -88 Q8 -78 40 -88" fill="none" stroke="#6e3f7e" stroke-width="7" stroke-linecap="round"/>'
LOLA_GLASSES = ('<circle cx="-33" cy="20" r="21" fill="#ffffff" fill-opacity="0.18" stroke="#4a3a5a" stroke-width="4.5"/>'
                '<circle cx="20" cy="19" r="21" fill="#ffffff" fill-opacity="0.18" stroke="#4a3a5a" stroke-width="4.5"/>'
                '<path d="M-12 18 Q-6 12 -1 18" fill="none" stroke="#4a3a5a" stroke-width="4" stroke-linecap="round"/>')
_TTAIL = f'<path d="M62 -40 Q128 -50 122 12 Q118 56 88 56 Q102 20 76 -10 Z" fill="{HAIR}" stroke="#1a0608" stroke-width="6" stroke-linejoin="round"/><ellipse cx="72" cy="-24" rx="10" ry="12" fill="#d24b5a" stroke="#1a0608" stroke-width="3.5"/>'
TEEN_TAIL = _TTAIL
SPIKES = "M-74 -6 L-80 -58 L-58 -44 L-58 -92 L-34 -56 L-22 -106 L-4 -60 L14 -108 L26 -60 L50 -96 L52 -50 L78 -66 L70 -20 L76 -4 L64 14 L-62 14 L-76 -4 Z"

def _eye_arc(cx, cy, w, sw):
    return (f'<path d="M{cx-w:.1f} {cy+6:.1f} Q{cx:.1f} {cy-12:.1f} {cx+w:.1f} {cy+6:.1f}" fill="none" '
            f'stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"/>')

def _eye_dot(cx, cy, s=1.0):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{5.5*s:.1f}" ry="{7.5*s:.1f}" fill="{INK}"/>'

def _eye_ring(cx, cy, s=1.0):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{12*s:.1f}" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{cx:.1f}" cy="{cy+1:.1f}" r="{4.2*s:.1f}" fill="{INK}"/>')

def _eye_lid(cx, cy, s=1.0):
    return (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{11*s:.1f}" ry="{8*s:.1f}" fill="#fff" stroke="{INK}" stroke-width="3.5"/>'
            f'<circle cx="{cx:.1f}" cy="{cy+2:.1f}" r="{3.8*s:.1f}" fill="{INK}"/>'
            f'<path d="M{cx-12*s:.1f} {cy-1:.1f} L{cx+12*s:.1f} {cy-1:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')

def _eyes(mood, pts, w, sw, s):
    out = ""
    for (cx, cy) in pts:
        if mood in ("laugh", "happy"): out += _eye_arc(cx, cy, w, sw)
        elif mood == "shocked": out += _eye_ring(cx, cy, s)
        elif mood == "suspicious": out += _eye_lid(cx, cy, s)
        else: out += _eye_dot(cx, cy, s)
    return out

def _brows(mood, pts, dy, w, sw):
    (x1, y1), (x2, y2) = pts
    y1 += dy; y2 += dy
    def arc(cx, cy, k):
        return f'<path d="M{cx-w} {cy+2} Q{cx} {cy-5+k} {cx+w} {cy+2}" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"/>'
    def line(xa, ya, xb, yb):
        return f'<path d="M{xa} {ya} L{xb} {yb}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"/>'
    if mood == "shocked":
        return arc(x1, y1 - 8, 0) + arc(x2, y2 - 8, 0)
    if mood == "worried":
        return line(x1 - w, y1 + 4, x1 + w, y1 - 8) + line(x2 - w, y2 - 8, x2 + w, y2 + 4)
    if mood == "suspicious":
        return line(x1 - w, y1 - 8, x1 + w, y1 + 4) + line(x2 - w, y2 + 4, x2 + w, y2 - 8)
    return arc(x1, y1, 0) + arc(x2, y2, 0)

def _father_face_base(mood):
    eyes = [(-33, 20), (20, 19)]
    s = _eyes(mood, eyes, 15, 6.5, 1.1)
    s += _brows(mood, [(-33, 20), (20, 19)], -29, 19, 7)
    s += f'<path d="M-13 41 Q-7 34 2 41" fill="none" stroke="#3a1410" stroke-width="3" stroke-linecap="round"/>'
    mouth_in = "#410808"
    if mood == "laugh":
        s += f'<path d="M-33 55 Q-30 72 -7 74 Q18 72 23 55 Z" fill="{mouth_in}" stroke="{INK}" stroke-width="2"/>'
        s += '<path d="M-29 54 Q-6 68 19 54 L18 49 Q-6 58 -28 49 Z" fill="#e8e2d2"/>'
    elif mood == "happy":
        s += f'<path d="M-24 60 Q-6 74 14 60" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    elif mood == "shocked":
        s += f'<ellipse cx="-7" cy="68" rx="13" ry="17" fill="{mouth_in}" stroke="{INK}" stroke-width="3"/>'
    elif mood == "worried":
        s += f'<path d="M-24 68 Q-15 60 -7 68 Q2 76 10 66" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
    elif mood == "suspicious":
        s += f'<path d="M-22 66 L10 64" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    else:
        s += f'<path d="M-20 64 Q-6 70 8 64" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
    s += '<path d="M-37 50 Q-40 43 -25 42 Q-7 39 12 42 Q26 44 24 52 Q21 58 8 54 Q-7 51 -22 55 Q-36 58 -37 50 Z" fill="#120405"/>'
    s += '<path d="M-23 78 Q-7 83 11 78" fill="none" stroke="#4a1a0e" stroke-width="2.5" opacity="0.55" stroke-linecap="round"/>'
    return s


_MUST = '<path d="M-37 50 Q-40 43 -25 42 Q-7 39 12 42 Q26 44 24 52 Q21 58 8 54 Q-7 51 -22 55 Q-36 58 -37 50 Z" fill="#120405"/>'
_NOSE = '<path d="M-13 41 Q-7 34 2 41" fill="none" stroke="#3a1410" stroke-width="3" stroke-linecap="round"/>'

def _bline(a, b, c, d, w=7):
    return f'<path d="M{a} {b} L{c} {d}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'

def _father_face(mood):
    """Father face. laugh/happy/neutral/shocked/worried/suspicious come from the reference; angry and sad are extrapolated."""
    if mood == "angry":
        s = _eyes("neutral", [(-33, 20), (20, 19)], 15, 6.5, 1.1)
        s += _bline(-53, -14, -14, -1) + _bline(1, -1, 40, -14) + _NOSE
        s += f'<path d="M-24 76 Q-7 64 10 76" fill="none" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>' + _MUST
        return s
    if mood == "sad":
        s = _eyes("neutral", [(-33, 20), (20, 19)], 15, 6.5, 1.1)
        s += _bline(-53, -3, -14, -16) + _bline(1, -16, 40, -3) + _NOSE
        s += f'<path d="M-23 76 Q-7 66 9 76" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + _MUST
        s += '<path d="M-46 38 Q-53 52 -46 60 Q-39 52 -46 38 Z" fill="#8fd0f2" stroke="#2a6a92" stroke-width="2.5"/>'
        return s
    return _father_face_base(mood)

def _mother_face(mood):
    eyes = [(-26, 15), (26, 15)]
    s = ""
    for (cx, cy) in eyes:
        if mood in ("laugh", "happy", "neutral"):
            s += f'<path d="M{cx-9} {cy-3} Q{cx} {cy+4} {cx+9} {cy-3}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
        elif mood == "shocked": s += _eye_ring(cx, cy, 0.8)
        elif mood == "suspicious": s += _eye_lid(cx, cy, 0.8)
        else: s += _eye_dot(cx, cy, 0.8)
    s += _brows(mood, eyes, -13, 11, 3.5)
    if mood == "laugh":
        s += f'<path d="M-22 40 Q0 44 22 40 Q18 62 0 62 Q-18 62 -22 40 Z" fill="#fff" stroke="{INK}" stroke-width="3.5"/>'
    elif mood == "shocked":
        s += f'<ellipse cx="0" cy="48" rx="10" ry="13" fill="#410808" stroke="{INK}" stroke-width="3"/>'
    elif mood == "worried":
        s += f'<path d="M-18 50 Q-9 42 0 50 Q9 58 18 48" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    elif mood == "suspicious":
        s += f'<path d="M-16 48 L16 46" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
    else:
        s += f'<path d="M-22 42 Q0 58 22 42" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    return s

def _kid_face(kind, mood):
    r = KINDS[kind]["head"][2]
    ey = {"boy_stripe": 4, "boy_red": 7, "kid": -2}[kind]
    dx = {"boy_stripe": 24, "boy_red": 26, "kid": 20}[kind]
    w = {"boy_stripe": 13, "boy_red": 14, "kid": 11}[kind]
    sw = {"boy_stripe": 5, "boy_red": 5, "kid": 4.5}[kind]
    my = {"boy_stripe": 56, "boy_red": 40, "kid": 32}[kind]
    s_ = r / 75
    pts = [(-dx, ey), (dx, ey)]
    s = _eyes(mood, pts, w, sw, 0.95 * s_ + 0.15)
    if mood in ("worried", "suspicious", "shocked"):
        s += _brows(mood, pts, -22 * s_, 10 * s_ + 4, 4)
    gw, gh = (48, 26) if kind == "boy_stripe" else (38, 22) if kind == "kid" else (52, 26)
    if mood == "laugh" and kind in ("boy_stripe", "kid"):
        x = 4 if kind == "boy_stripe" else 0
        s += (f'<rect x="{x-gw/2}" y="{my-gh/2}" width="{gw}" height="{gh}" rx="{gh*0.3}" fill="#fff" stroke="{INK}" stroke-width="4.5"/>'
              f'<line x1="{x-gw/2}" y1="{my}" x2="{x+gw/2}" y2="{my}" stroke="{INK}" stroke-width="2.5"/>')
        for i in range(1, 4):
            s += f'<line x1="{x-gw/2+gw*i/4}" y1="{my-gh/2}" x2="{x-gw/2+gw*i/4}" y2="{my+gh/2}" stroke="{INK}" stroke-width="2"/>'
    elif mood in ("laugh", "happy"):
        mw = 26 if kind != "kid" else 18
        s += (f'<path d="M{-mw} {my} Q0 {my+8} {mw} {my} Q{mw*0.85} {my+26} 0 {my+26} Q{-mw*0.85} {my+26} {-mw} {my} Z" '
              f'fill="#fff" stroke="{INK}" stroke-width="3.5"/>')
    elif mood == "shocked":
        s += f'<ellipse cx="0" cy="{my+8}" rx="9" ry="12" fill="#410808" stroke="{INK}" stroke-width="3"/>'
    elif mood == "worried":
        s += f'<path d="M-14 {my+8} Q-7 {my} 0 {my+8} Q7 {my+16} 14 {my+6}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    elif mood == "suspicious":
        s += f'<path d="M-14 {my+8} L14 {my+6}" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
    else:
        s += f'<path d="M-16 {my} Q0 {my+14} 16 {my}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
    return s

POMPA_OUT = (f'<path d="M-92 -14 Q-112 -92 -48 -118 Q10 -158 78 -126 Q124 -96 104 -40 Q98 -20 92 -12 Q80 -62 30 -76 Q-30 -84 -70 -56 Q-86 -40 -92 -14 Z" fill="{HAIR}"/>'
             f'<path d="M-92 -14 Q-112 -92 -48 -118 Q10 -158 78 -126 Q124 -96 104 -40 Q98 -20 92 -12" fill="none" stroke="{INK}" stroke-width="{OUT_W}" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M-34 -106 Q18 -134 70 -106" fill="none" stroke="#5c3a3a" stroke-width="5" opacity="0.55" stroke-linecap="round"/>')
POMPA_CAP = f'<path d="M-120 -120 H120 V-20 Q100 -42 66 -56 Q24 -66 -18 -60 Q-62 -54 -84 -32 Q-100 -18 -120 -6 Z" fill="{HAIR}"/>'

def _mayabang_face(mood):
    """Mayabang (cocky guy). Flat cartoon like the rest: only thick strokes and flat shapes."""
    ex, ey = 31, 14
    pts = [(-ex, ey), (ex, ey)]
    def br(d): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    def ln(d, w=5.5): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
    nose = '<path d="M-9 36 Q0 29 9 36" fill="none" stroke="#3a1410" stroke-width="3" stroke-linecap="round"/>'
    s = ""
    if mood == "smug":
        s += _eye_lid(-ex, ey, 1.05) + _eye_lid(ex, ey, 1.05)
        s += br("M-54 -6 Q-32 -24 -10 -12") + br("M12 -6 L54 -8") + nose
        s += ln("M-22 60 Q4 68 30 46") + ln("M32 42 Q39 48 33 56", 3)
    elif mood == "shades":
        s += br("M-54 -14 Q-32 -32 -10 -20") + br("M10 -20 Q32 -32 54 -14")
        s += '<rect x="-58" y="-4" width="50" height="34" rx="12" fill="#111"/><rect x="8" y="-4" width="50" height="34" rx="12" fill="#111"/>'
        s += '<path d="M-8 6 Q0 1 8 6" fill="none" stroke="#111" stroke-width="5"/><path d="M-58 8 L-92 6 M58 8 L92 6" stroke="#111" stroke-width="5" stroke-linecap="round"/>'
        s += '<path d="M-47 2 L-33 22 M-38 2 L-30 12 M19 2 L33 22 M28 2 L36 12" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity="0.75"/>'
        s += nose + ln("M-22 60 Q4 68 30 46") + ln("M32 42 Q39 48 33 56", 3)
        s += '<rect x="14" y="52" width="7" height="8" rx="1.5" fill="#f2c230" stroke="#6a4a00" stroke-width="1.5"/>'
    elif mood == "laugh":
        s += _eyes("laugh", pts, 15, 6.5, 1.1)
        s += br("M-52 -10 Q-31 -24 -10 -10") + br("M10 -10 Q31 -24 52 -10") + nose
        s += (f'<path d="M-32 42 Q0 50 32 42 Q26 76 0 76 Q-26 76 -32 42 Z" fill="#410808" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
              '<path d="M-28 44 Q0 52 28 44 L26 54 Q0 62 -26 54 Z" fill="#e8e2d2"/><ellipse cx="0" cy="68" rx="13" ry="6" fill="#c24a4a"/>')
    elif mood == "sneer":
        s += _eye_lid(-ex, ey, 1.05) + _eye_lid(ex, ey, 1.05)
        s += br("M-54 -14 L-12 -4") + br("M12 -12 Q32 -26 54 -16") + nose
        s += ln("M-24 62 Q-4 56 14 58 Q26 58 32 46")
        s += f'<rect x="10" y="59" width="11" height="8" rx="2" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    elif mood == "proud":
        s += _eyes("happy", pts, 15, 6.5, 1.1)
        s += br("M-54 -14 Q-32 -32 -10 -14") + br("M10 -14 Q32 -32 54 -14")
        s += '<path d="M-10 37 Q0 28 10 37" fill="none" stroke="#3a1410" stroke-width="3" stroke-linecap="round"/>'
        s += ln("M-26 54 Q0 72 26 54") + ln("M-30 50 Q-33 54 -28 58", 3) + ln("M30 50 Q33 54 28 58", 3)
    elif mood == "dismiss":
        for cx in (-ex, ex):
            s += f'<ellipse cx="{cx}" cy="{ey}" rx="13" ry="11" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="{cx+3}" cy="{ey-5}" r="4.8" fill="{INK}"/>'
            s += f'<path d="M{cx-15} {ey-3} L{cx+15} {ey-3}" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity="0.0"/>'
        s += br("M-54 -10 L-12 -12") + br("M12 -12 L54 -10") + nose + ln("M-20 60 L22 60")
    elif mood == "shocked":
        s += _eye_ring(-ex, ey, 1.0) + _eye_ring(ex, ey, 1.0)
        s += br("M-52 -20 Q-31 -34 -10 -20") + br("M10 -20 Q31 -34 52 -20") + nose
        s += f'<ellipse cx="0" cy="60" rx="10" ry="13" fill="#410808" stroke="{INK}" stroke-width="3"/>'
        s += '<path d="M72 -12 Q62 6 72 14 Q82 6 72 -12 Z" fill="#8fd0f2" stroke="#2a6a92" stroke-width="2.5"/>'
    elif mood == "angry":
        s += _eye_dot(-ex, ey, 1.1) + _eye_dot(ex, ey, 1.1)
        s += br("M-54 -14 L-14 0") + br("M14 0 L54 -14") + nose
        s += (f'<rect x="-22" y="52" width="44" height="16" rx="5" fill="#f4ecdc" stroke="{INK}" stroke-width="4"/>'
              f'<path d="M-22 60 L22 60 M-11 52 L-11 68 M0 52 L0 68 M11 52 L11 68" stroke="{INK}" stroke-width="2" opacity="0.7"/>')
        s += ln("M-28 74 Q-26 62 -22 60", 3.5) + ln("M28 74 Q26 62 22 60", 3.5)
    else:  # neutral
        s += _eye_dot(-ex, ey, 1.1) + _eye_dot(ex, ey, 1.1)
        s += br("M-52 -8 Q-32 -14 -12 -8") + br("M12 -8 Q32 -14 52 -8") + nose + ln("M-20 58 Q0 62 20 58")
    return s

LOLO_HAIR = TATAY2_HAIR.replace("#2b2326","#dedbd5")
def draw_head(kind, mood="laugh"):
    """Head + hair + face, in head-local coordinates (origin = head centre). Returns (svg, (cx,cy))."""
    k = KINDS[kind]; cx, cy, rx, ry = k["head"]; r = rx
    cid = nid("hc"); out = []
    if k["hair"] == "anak": out.append(ANAK_TUFT)
    if k["hair"] == "anak_b": out.append(ANAKB_PIG)
    if k["hair"] == "nanay2": out.append(NANAY_BUN)
    if k["hair"] == "lola2": out.append(LOLA_BUN)
    if k["hair"] == "teen2": out.append(TEEN_TAIL)
    if k["hair"] == "spiky":
        out.append(f'<path d="{SPIKES}" fill="{HAIR}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>')
    out.append(f'<clipPath id="{cid}"><ellipse cx="0" cy="0" rx="{rx}" ry="{ry}"/></clipPath>')
    out.append(f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{k["skin"]}"/>')
    if k["hair"] == "lola2": hair = LOLA_HAIR
    elif k["hair"] == "teen2": hair = ANAKB_HAIR
    elif k["hair"] == "karibal": hair = KARIBAL_CAP
    elif k["hair"] == "nanay2": hair = NANAY_HAIR
    elif k["hair"] == "anak_b": hair = ANAKB_HAIR
    elif k["hair"] == "anak": hair = ANAK_HAIR
    elif k["hair"] == "tatay2": hair = TATAY2_HAIR
    elif k["hair"] == "lolo2": hair = LOLO_HAIR
    elif k["hair"] == "father": hair = FATHER_HAIR
    elif k["hair"] == "pompadour": hair = POMPA_CAP
    elif k["hair"] == "spiky": hair = bowl(r, 0.15)
    elif k["hair"] == "bob":
        hair = (f'<path d="M{-r-8} {-r-8} H{r+8} V26 H{-r-8} Z" fill="{HAIR}"/>'
                f'<path d="M-46 34 Q-52 -32 0 -44 Q52 -32 46 34 Z" fill="{k["skin"]}"/>'
                f'<path d="M0 {-r+2} Q-6 -55 0 -44" stroke="#3a1a10" stroke-width="3" fill="none"/>')
    else: hair = bowl(r, 0.22, 6)
    out.append(f'<g clip-path="url(#{cid})">{hair}'
               f'<ellipse cx="0" cy="0" rx="{rx-3}" ry="{ry-3}" fill="none" stroke="#5a2410" stroke-width="12" opacity="0.26" filter="url(#soft)"/></g>')
    out.append(f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="none" stroke="#1a0608" stroke-width="{OUT_W}"/>')
    if k["hair"] == "lola2":
        out.append(LOLA_TIE)
    if k["hair"] == "karibal":
        out.append(KARIBAL_OUT)
    if k["hair"] == "nanay2":
        out.append(NANAY_TIE)
    if k["hair"] == "pompadour":
        out.append(POMPA_OUT)
    if kind == "karibal":
        out.append(_mayabang_face(mood))
    elif kind in ("nanay2", "lola2"):
        lash = "" if mood in ("laugh", "happy") else "".join(f'<path d="M{a} {b} L{c} {d}" stroke="{INK}" stroke-width="3.8" stroke-linecap="round"/>' for a, b, c, d in ((-48, 16, -56, 9), (35, 15, 43, 8)))
        out.append(_father_face(mood).replace(_MUST, "") + lash)
    elif kind in ("anak_b", "teen2"):
        lash = "" if mood in ("laugh", "happy") else "".join(f'<path d="M{sx*36} 3 L{sx*43} -3" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>' for sx in (-1, 1))
        out.append(_anak_face(mood) + lash)
    elif kind == "anak": out.append(_anak_face(mood))
    elif kind == "tatay2": out.append(_father_face(mood).replace(_MUST, THIN_MUST))
    elif kind == "lolo2": out.append(_father_face(mood).replace(_MUST, THIN_MUST.replace("#120405","#e8e5df")))
    elif kind == "father": out.append(_father_face(mood))
    elif kind == "mayabang": out.append(_mayabang_face(mood))
    elif kind == "mother": out.append(_mother_face(mood))
    else: out.append(_kid_face(kind, mood))
    if kind == "lola2": out.append(LOLA_GLASSES)
    return "".join(out), (cx, cy)

MOODMAP = {
    "karibal": {"neutral": "neutral", "happy": "proud", "worried": "dismiss", "suspicious": "sneer"},
}
_EYES = {"father": [(-33, 20), (20, 19)], "tatay2": [(-33, 20), (20, 19)], "nanay2": [(-33, 20), (20, 19)],
         "lola2": [(-33, 20), (20, 19)], "karibal": [(-31, 14), (31, 14)],
         "anak": [(-26, 7), (26, 7)], "anak_b": [(-26, 7), (26, 7)], "teen2": [(-26, 7), (26, 7)]}
_ER = {"karibal": 15, "anak": 14, "anak_b": 14, "teen2": 14}
_MOUTH = {"father": (-36, 58, 22, 86, -7, 68), "tatay2": (-36, 58, 22, 86, -7, 68), "nanay2": (-36, 58, 22, 86, -7, 68),
          "lola2": (-36, 58, 22, 86, -7, 68), "karibal": (-36, 42, 38, 80, 2, 62),
          "anak": (-34, 30, 34, 76, 0, 48), "anak_b": (-34, 30, 34, 76, 0, 48), "teen2": (-34, 30, 34, 76, 0, 48)}

def _face_overlay(kind, mood, blink, mouth):
    k = KINDS[kind]; sk = k["skin"]; o = ""
    if blink and mood not in ("happy", "laugh", "proud", "shades") and kind in _EYES:
        r = _ER.get(kind, 14)
        for (ex, ey) in _EYES[kind]:
            o += (f'<circle cx="{ex}" cy="{ey}" r="{r}" fill="{sk}"/>'
                  f'<path d="M{ex - 11} {ey + 2} L{ex + 11} {ey + 2}" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>')
    if mouth > 0.08 and kind in _MOUTH:
        x0, y0, x1, y1, mx, my = _MOUTH[kind]
        o += (f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="10" fill="{sk}"/>'
              f'<ellipse cx="{mx}" cy="{my + mouth * 3:.1f}" rx="{11 + mouth * 5:.1f}" ry="{3 + mouth * 10:.1f}" fill="#410808" stroke="{INK}" stroke-width="3"/>'
              f'<ellipse cx="{mx}" cy="{my + mouth * 8:.1f}" rx="6" ry="{1.5 + mouth * 2:.1f}" fill="#d0707a"/>')
    return o

def draw(kind, x, y, scale=1.0, mood="laugh", left="down", right="down", flip=False,
         step=0.0, head=(0, 0, 0), look=0, blink=False, mouth=0.0, cloth=None, shadow=True, wobble=True):
    k = KINDS[kind]; b = k["body"]; out = []
    mood = MOODMAP.get(kind, {}).get(mood, mood)
    fillc = cloth or k["fill"]
    if shadow: out.append(f'<ellipse cx="0" cy="-2" rx="{k["shadow"]}" ry="9" fill="#1a0504" opacity="0.35" filter="url(#soft)"/>')
    if k["legs"]:
        L = k["legs"]; top = b["bot"] - 8; rx, ry = k["foot"]
        for sd_, ph in ((-1, step), (1, -step)):
            bx_ = L["cx"] + sd_ * L["bx"] + ph * 14; by_ = -18 - max(ph, 0) * 10
            out.append(limb(f'M{L["cx"] + sd_ * L["tx"]} {top} L{bx_:.1f} {by_:.1f}'))
            out.append(foot(bx_ + sd_ * 4, by_ + 13, 50 * sd_, rx, ry))
    late = []; after_head = []
    for _p, _s in ((left, -1), (right, 1)):
        (late if _p in ("hip", "chest") else after_head if _p == "face" else out).append(arm(k, _p, _s))
    bp = body_path(b); cid = nid("bc")
    out.append(f'<clipPath id="{cid}"><path d="{bp}"/></clipPath>')
    out.append(f'<path d="{bp}" fill="{fillc}"/>')
    inner = ""
    top, bot = b["top"], b["bot"]; hcx, hcy, hrx, hry = k["head"]; headbot = hcy + hry
    if kind == "father":
        inner += '<path d="M-90 -250 Q0 -222 90 -250 L90 -190 L-90 -190 Z" fill="#e4b074" opacity="0.32"/>'
        inner += '<path d="M-82 -232 Q0 -221 83 -232 L83 -212 Q0 -201 -82 -212 Z" fill="#5c1e03" stroke="#1a0a08" stroke-width="5.5" stroke-linejoin="round"/>'
    elif kind == "tatay2":
        inner += '<path d="M-90 -250 Q0 -222 90 -250 L90 -190 L-90 -190 Z" fill="#2f5a45" opacity="0.28"/>'
        inner += '<path d="M-90 -440 L-30 -440 L-60 -300 L-90 -300 Z" fill="#8ac2a2" opacity="0.22"/>'
        inner += '<rect x="-90" y="-236" width="180" height="24" fill="#26262b" stroke="#1a0a08" stroke-width="5"/>'
    elif kind == "karibal":
        inner += '<path d="M-96 -250 Q0 -222 96 -250 L96 -190 L-96 -190 Z" fill="#1d3f94" opacity="0.28"/>'
        inner += '<rect x="-100" y="-238" width="200" height="24" fill="#f4f4f4" stroke="#1a0a08" stroke-width="5"/>'
    elif kind == "lola2":
        inner += '<path d="M-96 -250 Q0 -222 96 -250 L96 -150 L-96 -150 Z" fill="#4a2a58" opacity="0.28"/>'
        inner += '<rect x="-100" y="-208" width="200" height="12" fill="#6e4a80"/>'
    elif kind == "teen2":
        inner += '<path d="M-90 -250 Q0 -226 90 -250 L90 -140 L-90 -140 Z" fill="#a63a66" opacity="0.25"/>'
        inner += '<rect x="-100" y="-178" width="200" height="14" fill="#f6b2cc"/>'
    elif kind == "nanay2":
        inner += '<path d="M-96 -250 Q0 -222 96 -250 L96 -150 L-96 -150 Z" fill="#7a2a34" opacity="0.25"/>'
        inner += '<rect x="-100" y="-268" width="200" height="26" fill="#f1dfb8" stroke="#1a0a08" stroke-width="5"/>'
        inner += '<rect x="-100" y="-208" width="200" height="12" fill="#8f2f3b"/>'
    elif kind == "anak_b":
        inner += '<path d="M-90 -250 Q0 -226 90 -250 L90 -140 L-90 -140 Z" fill="#5a3f9a" opacity="0.25"/>'
        inner += '<rect x="-100" y="-178" width="200" height="14" fill="#b69bec"/>'
    elif kind == "anak":
        inner += '<path d="M-80 -250 Q0 -226 80 -250 L80 -150 L-80 -150 Z" fill="#c98a14" opacity="0.28"/>'
        inner += '<rect x="-90" y="-186" width="180" height="12" fill="#e2493b" opacity="0.9"/>'
    elif kind == "boy_stripe":
        yy = top - 4; i = 0
        while yy < bot + 4:
            inner += f'<rect x="-80" y="{yy}" width="160" height="24" fill="{"#fc6a04" if i % 2 == 0 else "#fff1de"}"/>'
            yy += 24; i += 1
    elif kind == "mayabang":
        inner += '<rect x="-100" y="-236" width="200" height="22" fill="#17181a"/>'
    elif kind == "mother":
        import random
        rng = random.Random(4); row = 0
        for gy in range(int(top) + 14, 6, 26):
            for gx in range(-80, 90, 28):
                ox = 14 if row % 2 else 0
                inner += f'<circle cx="{gx+ox}" cy="{gy}" r="5" fill="#fff4f4"/>'
            row += 1
    out.append(f'<g clip-path="url(#{cid})">{inner}</g>')
    if kind == "father":
        out.append('<rect x="-16" y="-224" width="21" height="16" rx="2" fill="#e69308" stroke="#5a3604" stroke-width="2.4"/><rect x="-10" y="-219" width="9" height="6" fill="#7a4a06"/>')
        out.append('<path d="M17 -397 Q39 -400 62 -405 L64 -299 Q43 -292 22 -277 Z" fill="#fe7303" stroke="#2a0e03" stroke-width="6" stroke-linejoin="round"/>')
        out.append('<path d="M24 -391 L41 -394 L40 -292 L26 -282 Z" fill="#ffa02a" opacity="0.55"/><path d="M52 -401 L61 -403 L59 -299 L50 -296 Z" fill="#e05a00" opacity="0.6"/>')
    out.append(f'<path d="{bp}" fill="none" stroke="{INK}" stroke-width="{OUT_W}" stroke-linejoin="round"/>')
    if kind == "tatay2":
        out.append('<rect x="-17" y="-241" width="34" height="22" rx="3" fill="#c9ccd2" stroke="#3a3d44" stroke-width="3"/><rect x="-9" y="-235" width="18" height="10" fill="#7d828c"/>')
        out.append('<path d="M0 -395 L0 -318" stroke="#2f5a45" stroke-width="4.5" stroke-linecap="round"/>')
        for by in (-372, -343):
            out.append(f'<circle cx="0" cy="{by}" r="5" fill="#e8efe9" stroke="#1f3f30" stroke-width="1.8"/>')
        out.append('<rect x="24" y="-336" width="34" height="38" rx="4" fill="#5b9a78" stroke="#1a0a08" stroke-width="4"/>')
        out.append('<path d="M33 -336 L33 -352 M41 -336 L41 -350" stroke="#1a0a08" stroke-width="4" stroke-linecap="round"/>')
        out.append('<rect x="30" y="-354" width="6" height="8" fill="#e8c14a"/>')
        for sx in (-1, 1):
            out.append(f'<path d="M{sx*4} -398 L{sx*34} -394 L{sx*20} -362 Z" fill="#8ac2a2" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>')
    if kind == "karibal":
        out.append('<rect x="-21" y="-243" width="42" height="34" rx="6" fill="#c9ced8" stroke="#3a3f4a" stroke-width="4"/><rect x="-11" y="-234" width="22" height="16" rx="3" fill="#eef0f4" stroke="#7d828c" stroke-width="2"/>')
        out.append('<path d="M-28 -400 L0 -326 L28 -400 Z" fill="#a85a2a" stroke="#1a0608" stroke-width="5" stroke-linejoin="round"/>')
        out.append('<path d="M-22 -392 Q0 -338 22 -392" fill="none" stroke="#d7dbe2" stroke-width="5" stroke-linecap="round"/><circle cx="0" cy="-352" r="9" fill="#c9ced8" stroke="#4a4f5a" stroke-width="3"/>')
        for sx in (-1, 1):
            out.append(f'<path d="M{sx*26} -402 L{sx*76} -380 L{sx*40} -332 L0 -326 Z" fill="#8fb0f0" stroke="#1a0608" stroke-width="4.5" stroke-linejoin="round"/>')
        out.append('<path d="M0 -326 L0 -262" stroke="#1d3f94" stroke-width="4"/>')
        for by in (-304, -280):
            out.append(f'<circle cx="0" cy="{by}" r="4.5" fill="#eef2fa" stroke="#1a3a80" stroke-width="1.5"/>')
        out.append('<rect x="22" y="-306" width="18" height="12" rx="5" fill="#111"/><rect x="46" y="-306" width="18" height="12" rx="5" fill="#111"/><path d="M40 -301 L46 -301" stroke="#111" stroke-width="3"/>')
    if kind == "lola2":
        out.append('<path d="M-30 -396 L0 -336 L30 -396" fill="none" stroke="#1a0608" stroke-width="17" stroke-linejoin="round" stroke-linecap="round"/><path d="M-30 -396 L0 -336 L30 -396" fill="none" stroke="#d9c3e4" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>')
        out.append('<circle cx="0" cy="-322" r="9" fill="#e8c8f0" stroke="#4a2a58" stroke-width="3"/><circle cx="0" cy="-322" r="3.5" fill="#8a5a98"/>')
    if kind == "teen2":
        out.append('<path d="M-34 -324 Q0 -298 34 -324" fill="none" stroke="#1a0608" stroke-width="20" stroke-linecap="round"/><path d="M-34 -324 Q0 -298 34 -324" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>')
    if kind == "nanay2":
        out.append('<path d="M-30 -396 L0 -336 L30 -396" fill="none" stroke="#1a0608" stroke-width="17" stroke-linejoin="round" stroke-linecap="round"/><path d="M-30 -396 L0 -336 L30 -396" fill="none" stroke="#f1dfb8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>')
        out.append('<circle cx="0" cy="-322" r="7" fill="#e8b23a" stroke="#6a4a00" stroke-width="3"/>')
        out.append('<path d="M-12 -262 L-34 -278 L-34 -246 Z M12 -262 L34 -278 L34 -246 Z" fill="#d9c08c" stroke="#1a0a08" stroke-width="3.5" stroke-linejoin="round"/><circle cx="0" cy="-262" r="8" fill="#e8b23a" stroke="#6a4a00" stroke-width="3"/>')
    if kind == "anak_b":
        out.append('<path d="M0 -250 C-22 -268 -10 -284 0 -272 C10 -284 22 -268 0 -250 Z" fill="#f0709c" stroke="#7a2a46" stroke-width="2.5" stroke-linejoin="round"/>')
        out.append('<path d="M-34 -324 Q0 -298 34 -324" fill="none" stroke="#1a0608" stroke-width="20" stroke-linecap="round"/><path d="M-34 -324 Q0 -298 34 -324" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>')
    if kind == "anak":
        out.append('<polygon points="0.0,-280.0 5.3,-265.3 20.9,-264.8 8.6,-255.2 12.9,-240.2 0.0,-249.0 -12.9,-240.2 -8.6,-255.2 -20.9,-264.8 -5.3,-265.3" fill="#e2493b" stroke="#7a1d14" stroke-width="2.5" stroke-linejoin="round"/>')
        out.append('<path d="M-26 -322 Q0 -296 26 -322" fill="none" stroke="#c98a14" stroke-width="6" stroke-linecap="round"/>')
    if kind == "boy_red":
        for by in (-292, -258, -224, -190):
            out.append(f'<circle cx="0" cy="{by}" r="5" fill="#fff" stroke="#3a0a08" stroke-width="1.5"/>')
        out.append(f'<path d="M0 {headbot+4} L-22 {headbot-6} L-14 {headbot+20} Z M0 {headbot+4} L22 {headbot-6} L14 {headbot+20} Z" fill="#c01a18" stroke="#1a0a08" stroke-width="2.5"/>')
    if kind == "kid":
        for by in (-196, -170, -144):
            out.append(f'<circle cx="0" cy="{by}" r="4" fill="#b88a50" stroke="#3a1a08" stroke-width="1.2"/>')
        out.append(f'<path d="M0 {headbot+2} L-18 {headbot-6} L-12 {headbot+14} Z M0 {headbot+2} L18 {headbot-6} L12 {headbot+14} Z" fill="#e8892a" stroke="#1a0a08" stroke-width="2.5"/>')
    if kind == "mother":
        out.append(f'<path d="M0 {headbot+8} L-20 {headbot-4} L-14 {headbot+16} Z M0 {headbot+8} L20 {headbot-4} L14 {headbot+16} Z" fill="#fff" stroke="#1a0a08" stroke-width="2.5"/>')
    if kind == "mayabang":
        for sx in (-1, 1):
            out.append(f'<path d="M{sx*30} -378 L{sx*80} -420 L{sx*74} -366 Z" fill="#f4f6f6" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>')
        out.append('<path d="M-40 -405 Q0 -318 40 -405" fill="none" stroke="#f2c230" stroke-width="6" stroke-linecap="round"/>')
        out.append('<circle cx="0" cy="-361" r="11" fill="#f2c230" stroke="#6a4a00" stroke-width="3.5"/><circle cx="-3" cy="-364" r="3.5" fill="#fff3b0"/>')
        out.append('<path d="M0 -346 L0 -262" stroke="#0e8f85" stroke-width="4"/>')
        for by in (-322, -290):
            out.append(f'<circle cx="0" cy="{by}" r="4.5" fill="#f4f6f6" stroke="#0e6e66" stroke-width="1.5"/>')
        out.append('<rect x="-21" y="-243" width="42" height="36" rx="6" fill="#f2c230" stroke="#6a4a00" stroke-width="4"/><rect x="-11" y="-234" width="22" height="18" rx="3" fill="#fbe27a" stroke="#a8820a" stroke-width="2"/>')
    out.extend(late)
    hsvg, (hx, hy) = draw_head(kind, mood)
    hsvg += _face_overlay(kind, mood, blink, mouth)
    sq, dx, deg = head; pv = headbot
    jelly = (f'translate({dx} 0) rotate({deg} {hx} {pv}) translate({hx} {pv}) scale({1 + 0.13 * sq:.4f} {1 - 0.18 * sq:.4f}) translate({-hx} {-pv})')
    out.append(f'<g transform="{jelly}"><g transform="translate({hx + look * 3},{hy})">{hsvg}</g></g>')
    out.extend(after_head)
    sx = -scale if flip else scale
    flt = ' filter="url(#wob)"' if wobble else ''
    return f'<g transform="translate({x},{y}) scale({sx},{scale})"{flt}>{"".join(out)}</g>'

def head_only(kind, x, y, scale=1.0, mood="laugh"):
    hsvg, _ = draw_head(kind, mood)
    return f'<g transform="translate({x},{y}) scale({scale})" filter="url(#wob)">{hsvg}</g>'

KINDS["lolo2"]=dict(KINDS["tatay2"],hair="lolo2",fill="#9a8262",skin="#8a4e2c")
_EYES["lolo2"]=_EYES["tatay2"]; _MOUTH["lolo2"]=_MOUTH["tatay2"]
