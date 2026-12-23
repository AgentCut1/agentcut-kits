---
name: roblox-story-kit
description: Make a Roblox-style block-avatar story Short (9:16) entirely in code with headless Blender - blocky characters, coded 2D faces with lip sync, a rooftop set, word-timed captions and a sound mix. No Roblox account, no AI video. Use when the user wants a Roblox story Short or a new episode with these characters.
---

# Roblox Story Kit

Blender builds every shot from Python: blocky characters, props, a rooftop at sunset, cameras and lights. A web page draws the 2D faces (eyes, brows, mouth), one picture per frame, with automatic lip sync and blinks. ffmpeg mixes the sound and burns in the captions.

`ep01_bad_luck/` is a finished 55 s example ("My superpower is bad luck"). Keep `lib/`, replace the story.

## Before you start
Check for Blender 5.x, Python 3.10+, Google Chrome and ffmpeg. Tell the user what is missing and ask before you install anything. Then `pip install playwright pillow numpy openai-whisper`.
Download the free CC0 textures, sky and models the rooftop uses (about 20 MB, from Poly Haven):
```
python lib/get_ph.py 1k concrete_floor_worn_001:tex cedar_bridge_sunset_2:hdri exterior_aircon_unit:model plastic_crate_01:model potted_plant_01:model street_lamp_01:model
```
Prove the setup on the example first:
```
cd ep01_bad_luck
python tl.py
python ../lib/faces.py .
STILLS=st1 blender -b -P scene.py -- still 2.5,38.6 25
```
You must see the characters in `st1`. On Windows, if `blender` is not on PATH, use the full path to blender.exe.

## Files
| File | What |
|---|---|
| `lib/kit.py` | materials, rounded boxes, hair, the character rig |
| `lib/cast.py`, `lib/squad.py` | the hero, the villain, the Captain, the Doctor, the Sniper |
| `lib/props.py` | piano, cake, broom, coin, grape, pigeon, vending machine, lightning, dust |
| `lib/roof.py` | rooftop set. Keep cameras inside y -10..10, x -14..14 (walls) |
| `lib/film.py` | `put` `pose` `run` `tumble` `hand`, cameras `close` `wide` `shake`, lights, render |
| `lib/story.py` | voice -> word times, lip sync, face expressions `EX`, captions |
| `lib/face.html`, `lib/faces.py` | the coded faces. `LOOK` in face.html = one entry per character |
| `lib/mixer.py`, `lib/post.py` | sound mix; bloom, grade, captions, mp4 |
| `lib/get_ph.py` | downloads free CC0 Poly Haven textures, skies and models |

## The steps. Stop for the user's OK after 1 and after 6.
1. **Story.** One strange rule the viewer could test on themselves, a hero, a betrayal or twist that comes from the rule's exact wording. Under 45 s works best. Plant early everything the ending needs. Adults only. See `ep01_bad_luck/SCRIPT.md` for the format.
2. **Voices.** Any TTS or your own voice. One mp3 per speaker or take in `vo/`. Run Whisper with word timestamps on each one and save it as `vo/<name>.json`. Whisper stretches a word over the silence before it: fix that start time by hand.
3. **New folder.** Copy `tl.py`, `scene.py`, `mix.py` from `ep01_bad_luck`, plus empty `faces`, `frames`, `out`.
4. **`tl.py`.** `SEG` = voice pieces on the timeline (file, in, out, start, speaker, caption text), `KEYS` = expression changes, `CUTS` = shots. Run `python tl.py && python ../lib/faces.py .`. Lip sync, blinks and captions are automatic.
5. **`scene.py`.** One function per shot. Each starts from a clean stage (`reset`), so shots never break each other.
6. **Stills first.** `STILLS=st1 blender -b -P scene.py -- still 0.5,2.1 25`, then `python ../lib/sheet.py st1 st1.jpg 8 200`. Look at every shot at two or more moments. New folder each pass.
7. **Preview with sound** at half size: `SPP=20 FR=pv1 blender -b -P scene.py -- render 0 LAST 50`, `python mix.py`, `python ../lib/post.py NAME pv1`.
8. **Final.** `FR=frames blender -b -P scene.py -- render 0 LAST 100`, then `post.py`. A rerun skips finished frames, so it is safe to stop and restart.

## Sound
No music or sound effects are included (their licences do not allow sharing the files).
- Effects: put your own files in `sfx/` (or set `SFX_DIR`) using the names listed in `mix.py`, or change the names to yours. The example names come from Mixkit's free sound effects.
- Music: put your own track at the path `mix.py` passes to `mix()`. Use music you have the rights to.
- Missing files are skipped with a note, so the mix always runs. Read the table it prints: fix any voice line marked LOW.

## Rules
- Faces are only on the front of the head. In two-shots turn both bodies about 30 degrees to the camera.
- 9:16 is narrow: keep hands near the body, never let captions cover a face.
- A change every 1 to 2 s: a cut, a push-in, a head turn or an eye move.
- Music stops dead before the key line, and the drop lands on the hit.
- Make your own story and characters. Do not re-upload the example. Never use real Roblox assets, logos or other people's characters.
