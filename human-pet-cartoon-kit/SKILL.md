---
name: human-pet-cartoon-kit
description: Make a 60-second vertical ink-style cartoon in code, where every "but" is a new problem and every "so" is a fix that causes the next one. Use when the user wants a story Short like the one in the AgentCut video about codebruh, or says "human-pet-cartoon-kit".
---

# Human pet cartoon kit

Makes a flat 2D cartoon with thick ink outlines, drawn by code on a browser canvas. No AI image or video credits. The example is "Never give your human a phone": 20 story lines, 60 seconds, a purple one-eyed alien and a woman in a yellow hoodie.

## Needs
Node 18+, Google Chrome and ffmpeg. In `engine/` run `npm install` (puppeteer-core). Ask the user before installing anything. Set `CHROME` if Chrome is not at the default Windows path.

## Run the example
```
cd engine
W=540 H=960 node render.mjs stills 1,8,17,25.8,43,58.6 stills 1   # check frames first
W=1080 H=1920 node render.mjs video cartoon.mp4 24 1              # vertical, about a minute
W=1920 H=1080 CAP=0 node render.mjs video wide.mp4 24 1           # wide, no captions
```
The picture has no sound. The example's voice and music are not included.

## Steps (ask the user at each step)
1. **Story.** Use this prompt: "Write a sixty-second story. Line one: the simplest version. Then a new problem every five seconds. Every fix causes the next problem. End by flipping who's watching who." Every problem must be something a kid could draw. Name each fix out loud ("That's the charger."). Show the user the story and let them change it.
2. **Characters.** Change them. In `cart2d.js`, `woman()` is the human and `giant()` is the owner. Colours are at the top (skin, hoodie, hair, jeans, shoes, alien). Do not copy another channel's characters.
3. **Voice.** The user records it or makes it with any voice tool: calm, dry, like a nature show. Then get word times (Whisper) and write them to `cwords.json`: `starts` = when each story line begins, `words` = [word, start, end], `end` = the last word's end. Set `DURATION` in `cart2d.js`.
4. **Stills.** One `case` per story line in `draw()`. Render one still per line and look at every one before any video. Check: hands on the right side, nothing cut off, tags not on top of captions.
5. **Movement.** One movement per line, on the word that names it (`S(a, b)` eases from second a to b). The camera always drifts a little. Cut exactly on "but".
6. **Sound.** Voice, one quiet music bed, one small sound per action. About -14 LUFS.

## Rules
- Copy the recipe, never the channel's videos, characters or story.
- Make your own story. Do not re-upload the example.
