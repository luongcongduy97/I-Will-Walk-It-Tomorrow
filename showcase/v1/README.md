# I'll Walk It Tomorrow: trailer (v1)

A 69-second YouTube trailer. English on screen, music only, no shot longer than 6 seconds. Every picture is recorded live from the game, frame by frame, 1920x1080 at 60 fps.

It stops before the last nine steps: scenes 6 to 8 of `design.md` are not shown, quoted or hinted at.

| File | What it is |
|---|---|
| `trailer.mp4` | the finished video (not in git, it is made by the commands below) |
| `thumbnail.jpg` / `thumbnail.png` | the YouTube thumbnail (1280x720 / 1920x1080), also the very first frame of the video |
| `shots.mjs` | the timeline: order, length in bars, captions |
| `acts.mjs` | what happens in each shot: which night, which debts, the camera |
| `film.mjs` | records the shots from the running game with a clock that is stepped by hand |
| `music.py` | the original score, written and synthesised in numpy |
| `edit.html`, `edit.mjs` | captions, transitions, thumbnail, title and the final join |
| `storyboard.md` | the shots in order |

## Make it again

Needs Node with Playwright and Chromium, ffmpeg, Python 3 with numpy, and internet access (the game loads three.js and its fonts from a CDN). In this folder:

```bash
node film.mjs --preview                  # five frames per shot and one contact sheet, to check the framing
node film.mjs                            # records everything into out/clips (slow without a graphics card)
python3 music.py out/music.wav
node edit.mjs --at 0,3.2,40              # stills at these seconds
node edit.mjs --out trailer.mp4
```

Record single shots again with `--only S05,S08`. Several copies can record at once: `--jobs 4 --part 0` to `--part 3`. Set `OUT` to work in another folder.

A fresh browser profile is used, so your own save is never touched. The game file is read, never changed: the copy served to the camera only gets sharper footprint numbers, because the film goes closer than the game does.

## Music: "Owed Steps"

A waltz in D at 120 bpm. One bar is 1.5 s and every cut lands on a downbeat.

- **The missing note.** Each phrase opens with a hole where its D should be. The hole is filled once, under the title.
- **Borrowed music.** Glass plays the phrase first, while tomorrow's self runs. Harp and music box play the same notes back later, one note to a step.
- **The snowball.** The low strings start with 3 notes to a bar and gain more with every bar, up to 12, until the ball bursts.
