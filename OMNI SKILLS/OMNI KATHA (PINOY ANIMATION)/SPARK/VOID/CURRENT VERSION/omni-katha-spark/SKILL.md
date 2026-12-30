---
name: omni-katha-spark
description: OMNI KATHA SPARK, the fast lightweight 2D version of OMNI KATHA STUDIO. Makes narrated cartoon mystery or story videos in the Pamilya character style, in Tagalog, English or another language, with minimal tokens and quick renders. Use when the user says "katha spark", or wants a quick, light, draft or token-saving animated story. For 3D worlds or FPV drone camera work, use OMNI KATHA STUDIO.
---

# OMNI KATHA SPARK

Flat 2D, 24 fps, 720p. Speed and low token use come first.

## Token rules
- Reply in the user's language (often Taglish), short and direct.
- **Do not open the files in `scripts/`.** Everything needed is on this page. Read one only to fix an error it raised.
- Look at images only twice: the storyboard, and one contact sheet if a fix is needed.
- Edit single lines of `story.txt`; never rewrite the whole file for a fix.

## Flow
1. Ask once, only for what is missing: ratio, length, language, genre. Defaults: 9:16, 30 s, Tagalog, mystery.
2. Offer 3 one-line ideas (skip if the user has a story or script).
3. Script, one line per scene, 5 to 9 words (about 2.3 words/s Tagalog, 2.5 English). Flow: hook, suspicious event, development, clues, twist. Decide the truth first; every clue is shown and paid off. Wait for approval.
4. Get the voice-over (optional; without it the video is silent with estimated timing).
5. Write `story.txt`, run `board`, send the storyboard, wait for approval.
6. Run `video`, deliver `<slug>_v1.mp4` (then `_v2`, never overwrite).

```bash
python scripts/spark.py story.txt check    # no browser: timing and warnings
python scripts/spark.py story.txt board    # storyboard.jpg
OUT=slug_v1.mp4 python scripts/spark.py story.txt video
```
Long video or tool time limit: render parts with `T0=0 T1=20 OUT=a.mp4`, cutting at scene boundaries, then join with ffmpeg concat (`-c copy`).
`RES=1080` or `FPS=30` only if asked. Needs Python, playwright (Chromium), Pillow, numpy, ffmpeg.

## story.txt
```
ratio 9:16
audio voice.mp3
h = house_front_night
k = kitchen_night
# place | shot focus | cast | props | narration
h | wide          | mother=-100,neutral            | -          | Alas dose ng gabi, tahimik ang bahay.
h | close mother  | mother=-100,shocked,down,face  |            | Biglang may kumatok nang tatlong beses.
h | med letter    |                                | letter@150 | Sulat lang ang naiwan sa labas.
k | med father    | father=-400>-80,worried*       | cup@200    | Bakit gising pa ang asawa niya?
```
- **Shot:** `wide`, `med`, `close`, optionally followed by a character or prop to focus on.
- **Cast:** `type=x,mood,leftArm,rightArm`, separated by `;`. `x>x2` walks. `*` after the mood moves the mouth with the audio. Empty = same as this place's previous line, `-` = nobody.
- **x:** 0 is centre; keep people 250 apart, within -600 to 600. Adults are about 440 tall.
- **Props:** `name@x` or `name@x,y` (y negative is up), separated by `;`. They show only on lines that list them.

| | values |
|---|---|
| types | father, mother, lola, lolo, boy, girl, teen, karibal (cocky man) |
| moods | neutral, happy, worried, shocked, suspicious, laugh, angry, sad (karibal: smug, shades, sneer, proud, dismiss; no sad) |
| arms | down, up, point, chest, face, hip, out |
| props | key, letter, note, box, phone, photo, ring, money, bag, cup, flashlight, footprint, plant, wilted |
| places | farm, orchard, rice_field, house_front, village, village_street, nipa_village, forest, forest_path, river, bridge, beach, mountain_trail, market, town_street, plaza, church_exterior, school_yard, cemetery, cave, highway, building_exterior, room, living_room, bedroom, kitchen, classroom, hospital_room, office, shop, church_interior, hallway, library, attic, cellar, jail_cell, restaurant |

Place = name, then optional `_rain` or `_fog`, then `_day`, `_dawn`, `_dusk` or `_night` (`forest_fog_night`).

## Quality rules
- What is said is on screen at that moment. Nothing appears early.
- No captions in the video. No camera roll.
- Keep the Pamilya style; do not redesign characters.
- One place per location in the story. Same place = continuous camera; new place = straight cut.
- Character already on stage stays in the next line's cast unless they walk out.
