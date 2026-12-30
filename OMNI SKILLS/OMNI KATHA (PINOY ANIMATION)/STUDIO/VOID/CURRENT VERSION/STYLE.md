# Character style (Pamilya style) for the mystery animation

**Approved hybrid composition:** these characters are 2D flat animation layered into a semi-realistic 3D world environment. Keep the characters intentionally graphic and outlined; do not make them 3D or realistic. The 3D background must use natural perspective, PBR-style materials, detailed but restrained textures, cinematic lighting, and soft shadows.

Flat 2D cartoon, stick-figure inspired. The look is fixed. Do not redesign it and do not give the style a character name.
Source of truth: `assets/character_sheet.png` (whole cast at video scale), `assets/sheets/*.png` (full sheet per character:
3 poses, palette, expressions) and `scripts/pamilya_style.py` (exact shapes, line weights, colours, faces).

## Global rules (every character)
- Big round head, no neck, no ears, no ear nub. Thick smooth dark outline (#1a0608, about 10.5 units on head and body).
- Faces stay flat cartoon: simple thick strokes and flat shapes only. No realistic eyes, no eyelids or highlights, no face shading,
  no wrinkles, no lips, no blush. A soft inner rim shadow on the head is allowed.
- Body is the clothing: straight-sided, a little wider at the bottom, flat softly rounded bottom. Sides go straight up into the head.
  No shorts, skirt piece or sleeve flaps. Flat colours with a little soft shading.
- Thin black stick arms and legs (about 7.5 units, round caps), small dark round hands (no fingers), tiny coral-red slanted feet (#f94338).
  Every arm starts at the shoulder on the body's side edge and every hand stays on the end of its arm.
- Background has no outlines; the character always keeps its outline so it stands out.
- Solid dark hair (#2a100f) drawn like a cap, every character has hair. A new character gets new hair and clothes on the same body.
- Keep the outline weight when scaling.

## Cast (project `type` -> character)
| type | who | look |
|---|---|---|
| father | Tatay | warm brown skin #8f4a26, short side-part hair with grey temples, thin mustache, green polo #4f8a6b with collar, pocket and pen, black belt, silver buckle |
| mother | Nanay | skin #a65a2f, black bun with red tie, side-swept bangs, eyelashes, maroon dress #b8434f, cream V trim, cream sash with gold buckle and bow, gold pendant |
| lola | Lola | skin #a05a32, grey bun with plum tie, round glasses, plum dress #8a5a98, lilac V trim and brooch |
| boy | Anak (boy) | skin #9a4b24, short hair with one standing tuft, yellow tee #f5b83d, red star, red hem band |
| girl | Anak na babae | skin #9a4b24, bangs and two pigtails with red ties, eyelashes, purple dress #8e6fd0, white round collar, pink heart |
| teen | older girl | like the girl but taller, one ponytail with red tie, pink dress #e8709a, white round collar |
| karibal | cocky man | skin #a85a2a, swept-up black quiff, blue open-collar shirt #2f5fd0 with light-blue collar, silver chain and pendant, shades hooked on the shirt, white belt with silver buckle |

New extra characters: build a new kind in `scripts/pamilya_style.py` on the same body (new hair, outfit, accessories), add it to
`TYPES` and `_TOP` in `scripts/characters.py`, and keep clothing colours distinct from the rest of the cast.

## Moods
`neutral, happy, worried, shocked, suspicious` work on every type. Also `laugh, angry, sad` (all types except karibal's `sad`),
and for karibal `smug, shades, sneer, proud, dismiss` (happy = proud, worried = dismiss, suspicious = sneer).
Blink, talking mouth (`talking`), head "pitik" (jelly) and `look` are handled by `character()`.

## Arm poses
`down, up, point, chest, face` as in SKILL.md, plus `hip` (hand on hip) and `out`. A `face` hand rests on the cheek and is drawn over the head.

## Heights (world units, ground y=0)
father 450, karibal 450, mother 480 with bun, lola 450, teen 395, boy 320, girl 310. Adults stay about 440 to 480 tall, doors 560, houses about 1250.

## 3D world backgrounds (mandatory for final hybrid renders)
Characters are never redrawn in 3D; they keep this style exactly and stand on the 3D ground as a flat overlay. The 3D world around them is semi-realistic and cinematic: physically based materials, subtle wood/stone/soil/foliage textures, natural light response, soft shadows, atmospheric perspective, and detailed environment dressing. Backgrounds have no heavy cartoon outlines. Keep color grading warm and readable. A semi-realistic look is a later, separate option.
