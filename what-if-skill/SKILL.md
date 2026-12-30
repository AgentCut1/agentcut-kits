---
name: what-if-skill
description: Make a drawn "What If You..." video in Claude Code, from idea to finished mp4 - pick an idea that already worked, design your own hero, write the story, time every shot to the voice, draw it, and check it. Use when the user says "make a what if video", wants a What If story like the one in the AgentCut video, or asks to change or continue one made with this skill.
---

# What If video

The engine in `engine/` drew the 25-minute film from the AgentCut video. It draws every shot with code, so there are no AI video credits. You (Claude) write the shot list; the engine draws it.

Prompts from the video: `PROMPTS.md`. Every word you can use in a shot: `SHOTS.md`. The final check: `CHECK.md`.

## First time ("Install this skill, and check my computer")
1. Copy this whole folder to `~/.claude/skills/what-if-skill`, so it works in every new chat. Work from that copy.
2. `cd engine` and run `python film.py check`. It lists what is missing. Ask before installing anything.
3. Draw the example, so you know it works here:
```
python voice.py fake script_example.txt
python film.py sheet example        # one still per shot, about 2 minutes
```
Look at `out/example.jpg` yourself before you go on.

## When the user says "make a what if video"
You need three things: **the place, the hero, the twist.** Ask only for what the user did not say yet, one at a time. For the twist, offer three ideas. Then work through the steps without stopping, and stop at the page of pictures in step 4: the user looks at it and says what is wrong. Draw the full video only after they say so. Start with a 10-second scene, about 4 to 6 shots, even if they want a long film.

**1. Idea.** If they have no idea yet, offer five places nobody wants to be stuck in, and let them pick.

**2. Look.** Set the hero in the film file (see SHOTS.md, "Your own hero"). Do not copy another channel's character. Build the new place as a set (SHOTS.md, "A new place"). Draw one still, list every difference from what the user wants, fix the biggest one, and repeat.

**3. Story and voice.** Four rules: say "you"; show the biggest moment first; every win makes it worse; end with something nobody saw coming. Save the words as `engine/script.txt`. Then make the voice BEFORE any pictures:
- a recording or an AI voice: `python voice.py real script.txt voice.mp3`
- no voice yet: `python voice.py fake script.txt`

If the voice changes later, run it again. The shots move by themselves.

**4. One line, one shot.** Write `engine/film_<name>.py`. Every line of the story becomes one `S(...)`: who is in it, where the camera is, the one thing that moves. Then:
```
python film.py list <name>      # shot times; stops at words it cannot find in the voice
python film.py sheet <name>     # the whole film on one page
```
Look at the page. Write down what is wrong, fix those shots, and draw only those again: `python film.py sheet <name> 0012 0015`. Show the user the page only when it passes `CHECK.md`.

**5. Movement.** Put `hit=(seconds,)` with `amp=16` on every big hit. The engine then holds, shows one black and white frame, one black frame, shakes, and lets go.
```
python film.py draw <name>              # slow: hours for a long film. It picks up where it stopped. Run only one job at a time
python film.py motion <name> 0012 0015  # 4 moments of a shot
```

**6. Movie and check.**
```
python film.py movie <name> music.mp3   # music is optional
python film.py pops <name>              # things that appear or vanish by themselves
```
Go through `CHECK.md` for every shot, fix, and only then show the user the video.

## Sound
`fx=[(seconds, 'name', dB)]` on a shot plays `engine/sfx/name.wav` (or .mp3). The folder is empty: the sounds in the film came from a free library that does not allow passing the files on. Ask the user to put their own there.

## Be honest about
- It was only tested on Windows 11 with Blender 5.2. On another system, run the example first.
- A 10-second scene takes minutes. A long film takes many hours: let it run overnight.
- The hallways, hero and tall man are ready. Any other place has to be built, and the first try will not look right.
