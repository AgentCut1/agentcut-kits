---
name: pet-short-kit
description: Make a vertical 3D cartoon pet Short (1 to 2.5 minutes) entirely in code, from a topic to a finished mp4. No AI video, no Blender. Use when the user wants a pet care Short, a "never do this to your dog" Short, or another episode with this dog.
---

# Pet Short Kit

One WebGL shader draws a cartoon world (kitchen, living room, street) and a beagle. `engine/tl.js` says what happens at every second. Chrome renders it frame by frame, ffmpeg makes the mp4.

`engine/` already holds a finished 2 minute example ("never pull your dog away from a smell"). Keep the engine, replace the story.

## Before you start
Check for Node 20+, Google Chrome, ffmpeg and Python 3.10+. Tell the user what is missing and ask before you install anything. Then run `npm install` in `engine/`, and `pip install kokoro-onnx soundfile openai-whisper numpy`. The two Kokoro model files are linked at the top of `voice/make_voice.py`.
Prove the setup first: `cd engine && node render.mjs sheet "1,24,60,95" sheet.jpg`. You must see the beagle.

## The steps. Stop for the user's OK after 1 and after 4.
1. **Story.** Ask for one pet mistake. Find 2 reliable sources for every fact (kennel clubs, vets, studies) and show the links. Offer 3 titles that start with "Never" or name the mistake. Write it as a chain, 300 to 450 words:
   - "If you do X, he already has a home. But..." Every fix creates the next problem. Each fix ends with "That's the ___."
   - About halfway: "Now he really has everything. Until..." and the real topic starts.
   - The last line ("And that's how") runs into the first line, so the Short loops.
   - Short words, one idea per sentence, no medical promises, no animal in pain or danger.
   New topic, new script. Never copy another channel's words, character or shots.
2. **Voice.** Put the lines in `voice/story.json` as `["text", pause after]`. Run `python voice/make_voice.py`, then `python voice/time_words.py`. This writes `engine/vo.js` with the time of every word. Do this before any animation.
3. **Animation.** Rewrite `tl.js` from the word times. Set `DURATION` to the length of voice.wav plus 0.1.
   - `path` `[t, x, z, heading]`: where the dog stands. x -2 kitchen, 0 to 3 living room, 5 and up street. `cut(...)` moves the dog at once, only while the camera looks elsewhere.
   - `posture`: stand, sit, lie, curl, splay, bow. `head`: fwd, eat, sniff, chew, pole, curl, or angles `{na, pit, yaw, rol}`.
   - `CAM` `[t, camera position, look at, follow]`: one flying camera, no cuts, between rooms in about half a second.
   - `pr[...]` in `state()` places the props. An object lands when its word is spoken.
   - `overlay.js`: captions are automatic. Change `LABEL` and the timed drawings to the new story, delete the old ones.
   - A new object or animal needs new shapes in `shader.js` (functions `map` and the colour function). Make one test picture of it first.
4. **Preview, never render first.** `node check.mjs` (nan must be 0, leg stretch under 1), then `node render.mjs sheet` with 2 to 3 times per sentence, and open the picture. Look for: someone standing between camera and dog, a hidden face, action under the caption (keep it above 70% of the height), paws through the floor, props that float, an angry look (film eating and chewing from the side). Fix, make a new sheet, repeat until clean. Then `node render.mjs preview preview.mp4` for the user.
5. **Render.** `node render.mjs video picture.mp4`.
6. **Sound.** List effects in `sound/cues.json`, then `python sound/mix.py engine/picture.mp4 final.mp4 music.mp3`. `node steps.mjs` prints the paw step times.

## Rules
- Story: at least 5 small problems, each with a fix and a "That's the X" line, in flowing cause-and-effect sentences (about 10 words on average), a false ending, 2 facts with real numbers, 2 jokes you can see.
- Picture: at least 4 places with one outdoors, a new action, prop or camera size every 2 to 3 seconds, no animal lying still for more than 4 seconds.
- Report what you really saw in the sheet, including the ugly parts.
- YouTube: not "made for kids" unless the user decides so. Put the sources in the description.
- Music and effects must have a license that allows YouTube. Ask the user for the files, none are included.
