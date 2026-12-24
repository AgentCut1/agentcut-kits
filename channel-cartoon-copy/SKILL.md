---
name: channel-cartoon-copy
description: Break down a faceless cartoon story channel and make your own 2-minute cartoon in the same kind of style, in code (three.js toon characters on free AI-picture backgrounds), with scene-by-scene side-by-side checks. Use when the user wants to copy the recipe of a cartoon story channel like the one in the AgentCut video about @TOI-Histoire, or says "channel-cartoon-copy".
---

# Channel cartoon copy

Copies a channel's RECIPE and LOOK, never its videos. You end with your own story, your own characters and your own sound.

Everything in `engine/` is code: flat-white round heads, half-closed eyes, a thick navy outline, a cap, hoodies (toi.js `tp()` on top of ball.js `person()`), rendered with three.js in headless Chrome. Backgrounds are pictures you make with a free AI image tool (the example used Google Flow) and put on a plane behind the characters. `engine/story16.js` is the full example: 72 shots, 2:07, a kid who can copy any skill by watching once.

**Read `MISTAKES.md` before the first still** and check every still against it. It lists what went wrong in the example's five tries and the fix for each.

## Needs
Node 18+, Google Chrome, ffmpeg, Python 3 with numpy. In `engine/` run `npm install` (puppeteer-core). Ask the user before installing anything. Set `CHROME` if Chrome is not at the default Windows path.

## Run the example
```
cd engine
SHOTS=./story16.js W=1920 node render.mjs stills 6,40,60,120 stills 2   # check frames first
SHOTS=./story16.js W=1920 node render.mjs video cartoon.mp4 24 2         # the picture
```
The example's voice and music are not included. Bring your own voice (`VO=voice.mp3`) and your own licensed music (`MUSIC=music/`), plus 12 short sound effects in `sound/sfx/` (names are in `sound/mix.py`), then `python sound/mix.py`.

## Steps (ask the user at each step)
1. **Pull and rank.** List every video of the channel with views, dates and length (`yt-dlp --flat-playlist -J <channel>`). Rank each by views over the channel median, not raw views. Show the top 5 and what they share.
2. **Frame sheet + transcript.** One still every 2 s of their best video, and its transcript. Write down the recipe as numbered steps. The example found 8: the first line is the title; a power plus a number; a rival early; time jumps (that night, Friday, 2 weeks later); training looks like a game; a public payoff; a bored hero; a soft moment near the end.
3. **Pace.** Count their cuts per minute. Match it (theirs: one cut every 1.6 s; the example: 1.8 s).
4. **Your story.** Write a new story on the same 8 steps, about 2 minutes, in your own words. One rule: the power must fit that channel.
5. **One still first.** Render one character close-up and one wide shot. Put it next to their frame, fix ONE thing (eyebrows, head size, ink colour, framing), render again. Go through `MISTAKES.md`, hands first. Do not animate until the still matches.
6. **Sets.** Make 5-7 empty rooms with an AI image tool: same camera height, nobody in the picture. Save them as 1920x1072 jpgs in `engine/assets/bg/` and load them with `plate()` in your story file.
7. **Shots.** Copy `story16.js`. Each shot is `[start, set, (u, d, t) => {...}]`, timed to your voice. Text cards and inserts go in `overlay.js`.
8. **Sound.** One continuous voice, a calm bed about 18 dB under it, very few effects, loudness about -14 LUFS. Measure their audio and yours with the same tool before you say it matches.
9. **Side by side, scene by scene.** Put their scene left and yours right for every step of the recipe. Same or better, or fix it.

## Rules
- Never re-upload their clips or copy their characters, names, story or art. Copy the recipe.
- One render at a time. Several at once can crash the PC.
- Show the user stills before rendering a whole video.
- Say honestly where yours is weaker (the example: static backgrounds, less acting).
