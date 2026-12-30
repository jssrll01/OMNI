---
name: mystery-animation
description: Make narrated 2D animated mystery videos in the user's approved cartoon character style, from story idea to voice-over script, storyboard image and final MP4. Use whenever the user asks for a mystery animation, mystery story video, "mystery animation claude", or an animated mystery with narration, in Tagalog, English or another language.
---

# Mystery Animation

Skill version: 2.1 (one continuous 3D world, no pop-outs; approved 2026-12-22).

## Visual direction — mandatory hybrid style

The default production look is **2D flat characters inside a semi-realistic 3D world environment**. This is the approved visual direction for every new project unless the user explicitly requests another style.

- **Characters:** remain 2D flat cartoon illustrations with clean thick outlines, simple readable faces, consistent proportions, and the exact character designs in `STYLE.md` and the character sheets. Animate them as 2D cutout/rigged characters; do not convert them into 3D models or realistic humans.
- **World/environment:** build the complete setting as a 3D environment with real perspective, foreground/midground/background depth, physically placed objects, natural scale, and parallax. The environment should be **semi-realistic and cinematic**, not flat vector art and not toy-like toon shading.
- **Materials:** use softly detailed wood grain, plaster, stone, soil, foliage, fabric, glass, and water as appropriate to the location. Keep texture detail subtle and believable; avoid noisy, overly sharp, or photorealistic micro-detail.
- **Lighting:** use natural daylight, golden-hour, moonlight, or practical interior lighting according to the scene. Use soft directional shadows, ambient fill, contact shading, atmospheric depth, and restrained highlights. Preserve readable colors and do not let the background overpower the 2D cast.
- **Composition:** characters must feel grounded in the 3D space. Match their feet to the ground plane, keep scale and perspective coherent, and use environmental depth to frame the characters.
- **Separation:** maintain a clear visual distinction between the 2D outlined characters and the semi-realistic 3D background. Never add realistic skin, realistic facial detail, or 3D character models.
- **Render target:** cinematic vertical 9:16 by default, with clean edges, stable exposure, consistent color grading, and no captions or UI text.


This is the user's own spec. Follow every phase and rule, in order. Reply in the user's language (often Taglish), short and direct.

## Start-up
If the user has their own script, skip Phases 1 and 2 and go straight to Phase 3.
Ask together, only for what is missing:
1. **Ratio** (9:16, 16:9, 1:1, other)
2. **Length**
3. **Language**
4. **Genre** (pure mystery, or mystery plus family drama, suspense, horror, comedy, etc.)

## Phase 1: Story
Offer both: a numbered list of story ideas (title and one-line pitch, sized for the length and genre), or the user's own story. Wait for a pick.

## Phase 2: Voice-over script
Write the script to fit the length: about 2.3 words per second for Tagalog, 2.5 for English. Follow this flow:

| Stage | Share | Job |
|---|---|---|
| HOOK | 10% | A striking, specific moment that raises a question |
| SUSPICIOUS EVENT | 15% | Something concrete that does not add up |
| MYSTERY DEVELOPMENT | 30% | It gets stranger; each event follows from the last |
| CLUES / REVELATION | 25% | Clues connect and an answer seems to form |
| UNEXPECTED TWIST | 20% | The answer changes, and earlier clues now make sense |

The script must not be random:
- Before writing, decide the truth behind the mystery, then work backwards to the clues.
- Every line follows from the one before ("because of this", "so", "but").
- Every clue is planted on screen and paid off. The twist uses only things already shown.
- Name who, where, when and what. Clear and detailed, no vague filler.

Deliver two versions: without timestamps (for recording) and with timestamps and stage labels. One line per scene, each 2 to 4 seconds (about 5 to 9 words). Wait for approval.

## Phase 3: Audio and storyboard
Ask for the voice-over audio; suggest a short pause after each line so scenes sync exactly. When it arrives:
1. Open and read `ANIMATION.md` (Universal Animation Instructions) and `CAMERA.md` (Dynamic FPV Drone-Like Camera Movement). Then make the **Background plan** (see Backgrounds), then write `project.json` (format below), one scene per script line, `text` copied exactly.
2. `python scripts/render.py project.json align`. Check the printed timings; fix by hand any scene it flags, so each line's action starts where that line is spoken.
3. `python scripts/render.py project.json check` (backgrounds resolve, places listed, no cropped character), then `python scripts/render.py project.json storyboard`. Each storyboard caption also shows the scene's place. Look at the image, fix problems, then send the **full storyboard** (every scene) with a one-line list of the places used, and wait for approval.

## Continuity and staging (v2.1, approved; overrides older text where they differ)
The final video is rendered with `scripts/fpv_continuous.py` (not `fpv.py`; its docstring lists the project fields).
- **Staged in advance.** Build ONE 3D world holding every place as a station side by side along x (open-front rooms, far enough apart not to overlap). The camera flies from character to character and between stations, in step with the narration. See world `ilaw` in `scripts/bg3d.html` as the pattern; make a new world per story.
- **No pop-outs.** Never remove, swap or teleport a character or object while the camera can see it. Characters stay on stage, walk to new spots, and step aside if not in the current line. New characters walk in; new objects fade in. Give each object the same `id` in every scene so it glides instead of being replaced.
- **Smooth flight.** Camera curves must not overshoot on long flights (monotone tangents, already built in). Light and time-of-day changes go in `events`.
- **Check.** Make a contact sheet of the finished video and look at every scene change for popping, overlap and half-cut characters. Verify every frame in `chars3d/` opens before `assemble`; a broken one freezes the picture from that point.
- **Render time.** `RW=540` is acceptable on a slow CPU; rerun `bg` and `chars` until complete and give `assemble` up to 300 s.

## Phase 4: Render (FPV, 30 fps)
The final MP4 is rendered with `scripts/fpv_continuous.py` only. Do not use `render.py ... video`, `render3d.py` directly or `drone3d.py` (old demo, hard-coded story) for the final.
1. Build the 3D world for every place in the story (builder in `scripts/bg3d.html`, registered in `WORLDS`; `house_front` and `gulayan` exist).
2. Write `camera` (and `fx`) in project.json; see the top of `scripts/fpv.py` and the approved example `examples/project_fpv_gulayan.json`.
3. `python scripts/fpv_continuous.py project.json check` must print OK.
4. `still` at one moment per scene and camera move; look at them (grounded feet, heads in frame, no clipping).
5. `bg` (run again until complete), `chars` (run again until complete), `assemble`. Keep each run under the tool time limit (`BUDGET=260`, `RW=540`).
6. Confirm with ffprobe: 30 fps and length equals the audio. Look at a contact sheet of the finished MP4.
7. Deliver with a version in the filename: `<story_slug>_v1.mp4`, then `_v2`, `_v3` for each revision. Never overwrite an earlier version.

## Camera rules (mandatory; all of `CAMERA.md` applies)
- **30 fps** for the background, camera and characters. Never lower the background fps to save time.
- One uninterrupted flight from the first word to the last: no cuts, no teleport, no roll. Physically travel from one character to the other.
- Use the moves across the video: wide opening, dolly in, dolly out, lateral tracking, fly-by, close pass, orbit (azimuth about -35 to +30 degrees), elevated/aerial turn, wide ending.
- Alternate wide (visible height 1200-1550), medium (700-900), close-up (500-650) and extreme close-up (about 430, on the key emotion). Make real perspective changes, not flat zoom.
- A new camera key about every 2 to 3 seconds, so long lines never hold still. Ease through keys without stopping.
- The speaking or acting character stays large, with the head fully in frame. When a clue is named (mulch, wilted soil), the camera shows it while it is spoken.
- Characters stay flat 2D facing the camera and grounded at their 3D position. Keep them at fixed positions so the camera does the travelling.

## Rules (check all before sending anything)
**Sync, both directions.** What is on screen is what is being said, at the moment it is said. If a line names a key, a door or a shadow, it is visible in that scene (add it through `props`). Nothing appears before the narration reaches it.
**No captions** or on-screen narration text in the video. Scene text belongs only in the storyboard sheet.
**Scale.** Characters never look like giants. Outdoors the place's big landmark (the house, a church, a tree, a building) is far bigger than any person; it is visible behind the character when the close framing allows, and its scale is never faked.
**Alive, not a slideshow.** Head squeeze (below), blinking, breathing, arm poses, expression changes; walking where the story moves. Read `ANIMATION.md` (the user's Universal Animation Instructions, verbatim) before writing `project.json` and follow it for every character, animal, plant and environment element in every scene. Where it says head movements, the fixed head animation below is the head movement: no extra head shake.
**Head animation (fixed, do not change).** No continuous head shake. Every character's head gets one jelly "pitik" every 3 seconds, lasting exactly 0.5 seconds: an instant snap-in squeeze (about 0.03 s), then a jelly wobble (squash, stretch, squash) with overshoot that fades out, plus a small side shake and slight head tilt riding the same fade. Squeeze and shake start and end together within the 0.5 s. Implemented by `jelly()` in `scripts/render.py` and applied to the head in `draw()` of `scripts/pamilya_style.py` (called by `character()`); tune only if the user asks (`sq` strength 0.13 / 0.18, shake 6 units and 2.5 degrees). This is the head only: the camera never rolls.
**Backgrounds (universal, built from each story).** The final background is a 3D world environment with semi-realistic materials and cinematic lighting. Before writing `project.json`, read the whole script and write a Background plan: every distinct place the story visits (indoors or outdoors), its time of day and weather, and which scenes happen there. Then choose each place's background from `scripts/sets.py` (`python scripts/sets.py` lists every place, time, weather, layer and feature). This applies to every story, genre and setting.
- Match the story, not a default: location, events, atmosphere and context decide the background (a farm story gets a farm, a hospital scene a hospital room, a night search a night forest). No random, generic or unrelated background. Do not fall back on `outside_day` or `inside_day` when a better fit exists.
- Time and weather follow the narration: day, dawn, dusk, night; rain or fog when the story or its mood calls for it.
- One place, one look. Define each place once under `locations` and give every scene there `"loc":"name"`; scenes in the same place then share the same background and the same `back`. Change only `time` or `weather` when story time moves on (the layout stays identical). A place that comes back later reuses its entry.
- Nothing preset fits: compose it (a dict `bg` with `place` plus `add` layers/features, or `layers`/`features` lists), add a new place, layer or feature to `scripts/sets.py`, or dress a plain `room` with `back`. Keep proportions (adult 440, door 560, house about 1250).
- Backgrounds change only when the story changes place, time or weather. `check` prints every change so it can be compared with the story.
**Transitions.** No cuts at the pauses in the narration. The camera keeps moving through each pause and carries on into the next line as one continuous flow: the next line's camera starts at the position, height and zoom where the previous one ended. `align` still finds the pauses, but only to time what happens on screen to the voice-over (each scene's start and end); it does not place cuts. The first shot starts on the first word and the last ends on the last word. No whip pan, no fade, no other transition effect, and no camera roll or Dutch tilt. When the story moves to another place, the camera physically travels there (see `CAMERA.md`), with no cut. Limit: the flat `scripts/render.py` still renders each scene as its own shot, so tell the user plainly if a scene boundary in the flat video still jumps; a true continuous flight needs 3D mode.
**Camera.** Follow `CAMERA.md` (the user's FPV drone-like camera spec, verbatim) for every camera move and for shot composition (wide, medium, close-up, extreme close-up as the story action needs). Use FPV mode (`scripts/fpv.py`) for the final video so the camera physically moves through the 3D environment with perspective and parallax. Do not substitute flat 2D pans for 3D travel. There are no cuts at narration pauses (see Transitions): the camera moves in one uninterrupted flow from line to line. No camera roll or Dutch tilt, ever.
**Framing.** The character in focus is always the main subject and always on screen. Heads, faces and the key prop stay in frame; hands and feet may leave the frame when the shot is close.
**Hands** always stay attached to the arms; if not, redo.
**Characters** follow `STYLE.md`, `assets/character_sheet.png` and `scripts/pamilya_style.py` (the Pamilya style): flat cartoon, big round head with no neck and no ears, thick dark outline, straight-sided body that is the clothing, thin black stick arms and legs, small dark round hands, tiny coral feet, flat face (no realistic eyes, wrinkles, lips or face shading). No shorts, skirt piece or sleeve flaps. Cast: father, mother, lola, lolo (grandfather: white hair and mustache, brown shirt), boy, girl, teen, karibal (colours and looks in `STYLE.md`). A new character gets new hair and outfit details on the same body and a clothing colour not used by the cast. Do not give the style a character name.

## project.json
```json
{"ratio":"9:16","audio":"voice.mp3","locations":{"house":{"bg":"house_front_night"}},"scenes":[
 {"stage":"HOOK","text":"Alas dose ng gabi, may kumatok.","loc":"house","shot":"mcu","focus":"ana",
  "zoom":[1.0,1.2],
  "chars":[{"id":"ana","type":"mother","x":150,"mood":"shocked","right":"face","look":-1}],
  "props":[{"x":-150,"y":-40,"svg":"<circle r='20' fill='#e0bd85'/>"}]}
]}
```
- `locations` / `loc`: `"locations":{"farm":{"bg":"farm_dusk","back":"<svg dressing>"}}` defined once at the top; each scene there sets `"loc":"farm"` (it takes that `bg` and `back`; the scene's own `back` is added on top). A scene may instead set `bg` directly.
- `bg`: a place plus optional weather and time, written `<place>[_rain|_fog]_<day|dawn|dusk|night>` (for example `farm_dusk`, `forest_fog_night`, `hospital_room_night`), or a dict `{"place":"market","time":"day","weather":"rain","add":["lamp_posts"]}`. Outdoor places: farm, orchard, rice_field, house_front, village, village_street, nipa_village, forest, forest_path, river, bridge, beach, mountain_trail, market, town_street, plaza, church_exterior, school_yard, cemetery, cave, highway, building_exterior. Indoor places: room, living_room, bedroom, kitchen, classroom, hospital_room, office, shop, church_interior, hallway, library, attic, cellar, jail_cell, restaurant. The legacy names outside_day, outside_night, inside_day, inside_night, room_day, room_night still work (room = plain wall and floor, for rooms dressed with `back`). Anything else: build it from layers and features in `scripts/sets.py` or add a new place there, keeping house and door proportions.
- `shot`: mcu (default), medium, wide. These are minimum sizes: the renderer widens any shot so every character stays fully in frame, and outdoor shots are widened enough to show the place's landmark.
- `type`: father, mother, lola, boy, girl, teen (older girl, ponytail), karibal (cocky man). Optional `cloth`: ["#shirt colour"] (the first colour replaces the clothing colour).
- `mood`: neutral, happy, worried, shocked, suspicious (also laugh, angry, sad; karibal also smug, shades, sneer, proud, dismiss). `left`/`right`: down, up, point, chest, face, hip.
- `to_x` makes the character walk. `talking` true moves the mouth with the audio; use it only when that character speaks in the narration.
- `frame`: true by default. Set `"frame":false` on a character only when they must enter or leave the screen on purpose; every other character is kept fully on screen.
- `props`: SVG drawn in world units (ground y=0, adult about 440 tall). Draw clue objects large enough to read, or give the clue its own scene with `focus_x`, `focus_y`.
- `back`: optional SVG drawn behind the characters (furniture, windows) in world units, ground y=0. `props` are drawn in front.
- Change `focus`, `shot` and `zoom` from scene to scene.
- Test a short part before the full render: `T0=48 T1=58 OUT=sample.mp4 python scripts/render.py project.json video` renders only seconds 48 to 58 with the matching audio.
- `python scripts/render.py project.json check` needs no browser: it lists the background of every scene, where the place changes, and any scene where a character would be cropped.

Needs Python with playwright (Chromium), numpy and ffmpeg. (3D mode needs nothing more: three.js is bundled in `scripts/vendor/`.) Character shapes live in `scripts/pamilya_style.py`; `scripts/characters.py` maps project types to them and gives `render.py` the framing sizes (`BOUNDS`).


## 3D world mode (optional, `scripts/render3d.py`)
Use this when the user asks for a 3D world / 3D environment background. The default flat mode above is unchanged and stays the default.

**What it is.** The background is a semi-realistic 3D world built with three.js in `scripts/bg3d.html`: dimensional geometry, physically based materials, subtle surface texture, natural lighting, soft shadows, atmospheric depth, and detailed environment dressing: clapboard house with shingled roof and chimney, porch with posts, awning and pots, door with panels, windows with shutters, curtains and flower boxes, wall lantern, mailbox, garden lamp, picket fence, flower beds, bushes, rocks, stone-edged path, grass tufts, trees, hills, sky with sun or moon, stars or clouds, fireflies. The flat Pamilya characters (`STYLE.md`, unchanged) are drawn as a transparent overlay on the z=0 plane. The 3D camera sits exactly where the flat camera was, so the Framing and Scale rules above still hold; in 3D mode use `scripts/fpv.py` (one continuous camera flow, no cuts at pauses) and follow `CAMERA.md` with real physical camera movement and parallax. **Keep the semi-realism stylized and cinematic rather than photorealistic. Use physically based shading and subtle textures; avoid the old flat toon-shading look.**

**Worlds.** `"world3d":{"place":"house_front","time":"night"}` in project.json. World builders must match the actual story locations. The current bundled builder may contain only some locations; whenever a required location is missing (farm, forest, river, classroom, market, interior, etc.), add a dedicated builder function in `bg3d.html` and register it in `WORLDS` before rendering. Never fake a different location by reusing the house. Support all locations used in the approved background plan, with appropriate time-of-day variants. World units equal character units (adult 440, door 560, house about 1250).

**project.json in 3D mode.** Same fields as above (scenes, `text`, `chars`, `shot`, `focus`, `zoom`, `start`/`end` from `align`). Scenes need no `bg` or `loc`; `props` and `back` SVG are ignored. 3D props go in `objs`: `{"type":"box","x":-230,"state":"closed|glow|cake"}` (gift box, with a glowing gap under the lid, or open with a cake). Add new prop types in `bg3d.html` the same way. A working example is `examples/project3d_example.json` (10 s, silent audio).

**Environment quality check.** Before rendering the full video, inspect a still from every distinct location and time-of-day. Confirm believable material response, soft shadows, readable background detail, correct ground contact for 2D characters, and consistent world scale. If a place is missing, build it before continuing.

**Commands** (the renderer is slow on CPU, so each run stops after `BUDGET` seconds, default 220; run the same command again until it says complete):
1. `python scripts/render3d.py project.json still` with `T=seconds OUT=still.png`: composited look at one moment. Check it before the long render.
2. `python scripts/render3d.py project.json bg`: 3D background frames (720 wide, 15 fps per scene) into `bg3d/`. About 3 s per frame, so a 10 s video is 3 runs.
3. `python scripts/render3d.py project.json chars`: transparent character frames (30 fps, full size) into `chars3d/`. Fast.
4. `python scripts/render3d.py project.json assemble`: upscales the background, overlays the characters, adds the audio, writes `video3d.mp4`. Then check frames from the start and end of each scene as in Phase 4.
Camera changes snap to the 15 fps background frames; characters still animate at 30 fps. If the story changes, delete `bg3d/` and `chars3d/` before rendering again.