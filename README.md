<p align="center">
  <img src="assets/looks.jpg" alt="One photo of a lotus bud edited in eight looks: natural, vivid, film, golden, soft, dark, night, and black and white" width="100%">
</p>

<h1 align="center">photo-edit</h1>

<p align="center">
  <b>Your AI agent, editing like a careful photographer.</b><br>
  It looks at each photo, decides what suits it, edits it in LightCraft, then checks its own work.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/made_for-Claude_Code_·_Codex-d97757?style=flat-square" alt="Made for Claude Code and Codex">
  <img src="https://img.shields.io/badge/photos-RAW_+_JPG-4a7c59?style=flat-square" alt="RAW and JPG photos">
  <img src="https://img.shields.io/badge/LightCraft-0.22-6b5b95?style=flat-square" alt="Tested with LightCraft 0.22">
  <img src="https://img.shields.io/badge/system-Windows_11-3b6ea5?style=flat-square" alt="Tested on Windows 11">
  <img src="https://img.shields.io/badge/license-MIT-555555?style=flat-square" alt="MIT license">
</p>

<p align="center">
  <a href="#see-it">See it</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#copy-a-famous-look">Famous looks</a> ·
  <a href="#make-your-own-lut">Your own LUT</a> ·
  <a href="#the-eight-looks">Looks</a> ·
  <a href="#edit-your-photos">Edit your photos</a> ·
  <a href="#good-to-know">Good to know</a>
</p>

---

## See it

<table>
  <tr>
    <th width="35%">Plain version</th>
    <th width="35%">Finished edit</th>
    <th width="30%">What was decided</th>
  </tr>
  <tr>
    <td><img src="assets/temple-reflection-plain.jpg" alt="Upside-down reflection of a temple in water" width="100%"></td>
    <td><img src="assets/temple-reflection-edit.jpg" alt="The same photo turned over, so the temple stands upright in soft light" width="100%"></td>
    <td><b>Turn it over.</b><br><br>The temple was a reflection in water. Flipped and lightened, it stands up like a memory.</td>
  </tr>
  <tr>
    <td><img src="assets/lotus-plain.jpg" alt="Lotus bud among bright green leaves" width="100%"></td>
    <td><img src="assets/lotus-edit.jpg" alt="The same lotus bud, now the only bright thing in dark leaves" width="100%"></td>
    <td><b>Quiet the leaves.</b><br><br>The background goes dark and calm, so the flower needs no extra brightness.</td>
  </tr>
  <tr>
    <td><img src="assets/canal-boats-plain.jpg" alt="Wooden boats on a market canal" width="100%"></td>
    <td><img src="assets/canal-boats-edit.jpg" alt="The same boats, cropped lower with deeper contrast" width="100%"></td>
    <td><b>Follow the water.</b><br><br>Crop off most of the roof, deepen the contrast, and let the light on the canal lead in.</td>
  </tr>
</table>

## Quick start

You need Windows, [Git](https://git-scm.com), [Python](https://www.python.org) and an AI agent that runs on your computer. Run these in PowerShell, one at a time:

```powershell
winget install -e --id ArtCraft.LightCraft
```

```powershell
python -m pip install pillow
```

```powershell
git clone https://github.com/fahimisnthere/photo-edit-skill.git "$HOME\.claude\skills\photo-edit"
```

Have [Node.js](https://nodejs.org)? For Claude Code, this can replace the last command:

```powershell
npx skills add fahimisnthere/photo-edit-skill -g -a claude-code
```

Then ask your agent:

```text
/photo-edit Edit the best 5 photos in D:\DCIM\100MSDCF.
Only read the card, don't copy the RAWs. Tell me why you chose each edit.
```

That works in Claude Code. For every other tool, see [Use it with your AI tool](#use-it-with-your-ai-tool).

## How it works

1. **Reads your taste.** `taste.md`, in the `.photo-edit` folder in your home folder, holds what you have said about past edits, and it beats every general rule.
2. **Decides per photo.** What is it about, how should it feel, is colour the point or a distraction? It writes the reason down.
   Gave it [reference photos](#give-it-references)? It uses them as the target, and recommends something else if the result is not good.
3. **Edits.** Crop, light, skin, colour and soft local masks, in LightCraft. Your RAW files are only read, never changed.
4. **Checks itself.** A misspelled setting name in a recipe stops the script before any photo is edited, and it lists the valid names (full-form masks are not checked). It compares the edit with the camera's own picture and warns about lost detail, a darkened picture, noise and tilt. The darkness warning was tried on five photos; it judges the whole picture, so one dark face can slip through, and some photos are meant to be dark. Because small previews hide noise, it also saves full-size close-ups of a dark area and of any faces or hands it is pointed at (tried on four photos; the dark area it picks is not always the smoothest). If your AI tool can start a fresh helper, the helper judges `_blind.jpg` before you see it, without being told which side is the edit. It can miss faults or find ones that do not matter, so you still decide. Tried on two photos only, and not used for black and white.
5. **Knows when to stop.** Three rounds at most, then a look at a weaker version. The best one wins, not the newest.
6. **Remembers.** What you say about the result goes back into `taste.md`. What our own test photos taught us is in [deciding.md](references/deciding.md), under "What testing taught us". Each lesson comes from only a few photos, so the skill treats them as hints.

## Give it references

Words like "moody" or "clean" mean different things to different people. A photo you like shows what you mean, so the edit gets closer to it sooner.

```text
/photo-edit Edit D:\DCIM\100MSDCF\DSC01234.ARW.
Use C:\Users\me\Pictures\refs\alley.jpg as the reference. I like its dark shadows and warm lights, not the crop.
```

- **One to three photos is plenty.** Pick ones with similar light to yours: a night photo for a night photo.
- **Say what you like about each:** the colours, the light, the crop or the mood.
- **JPG, PNG or a screenshot.** Crop app buttons and borders off a screenshot. Save iPhone HEIC photos as JPG first.
- **Check `_reference.jpg`.** Your edit is on the left, your references beside it. The agent also gets numbers for brightness, colour and warmth, before and after.

It borrows the light and colour. It cannot turn midday into sunset, and a photo you love can still be the wrong match for yours.

**If the result is not good, it says so.** You get the version you asked for, plus one it recommends, with the reason. You choose. No reference in mind? Leave it out, and it decides from the photo alone.

## Copy a famous look

```text
/photo-edit Edit C:\photos\DSC01234.ARW with the preset C:\presets\my-film.xmp.
```

- **You have the preset or LUT:** it uses your real file (`.xmp`, `.lrtemplate`, `.lcpreset` or `.cube`) and tells you if part of it did not carry over from Lightroom.
- **You only know the name:** say "like Kodak Portra" or name a photographer. It recreates the look by eye. That is "inspired by", not identical.
- **It asks once if it is unsure,** and recommends something else if the look does not suit your photo.

Four film looks are ready to use. Just name one:

| Inspired by | Good for | Wrong for |
|---|---|---|
| Kodak Portra 400 | Portraits, people in daylight, bright streets, pink-looking skin (tried on five photos) | Night and orange street lamps; stage light not tested |
| Kodachrome 64 | Hard sunlight, travel, one strong colour | Stage light, dark scenes |
| CineStill 800T | Stage light that is too orange (night streets not tested yet) | Daylight, or photos that need the film's glow around lamps, which LightCraft cannot make |
| Bleach bypass (a film lab trick: faded colour, hard contrast) | Ugly stage colour, gritty subjects in hard light (tried on six photos) | Sunsets; dark stage photos lose shadow detail. Probably food and soft portraits |

Each was tested on only two to six photos, so treat them as a start. The recipes and sources are in [famous-looks.md](references/famous-looks.md).

Bought presets stay on your computer. This repo contains none, and the skill will not look for leaked copies.

## Make your own LUT

A LUT is one small file that gives many photos or videos the same colours. Collect pictures with a look you like, and get your own version of it.

```text
/photo-edit Make a LUT called quiet-green from the pictures in C:\Users\me\Pictures\refs.
Test it on C:\photos\DSC01234.ARW and C:\photos\DSC01240.ARW.
```

- **Give it 3 to 10 pictures** with the same look in different places. From one picture, nobody can tell the edit from the light.
- **It learns the style by eye,** builds it on your photos, saves a `.cube` file and tests that file on your photos.
- **Already have an edit you like?** Ask it to save that one as a LUT.
- **It holds colour and contrast only.** No grain, sharpening, crop or local edits, so it looks a little flatter than the full edit. Fix exposure and white balance first.
- **For video,** use it on normal-looking footage. Convert flat footage (S-Log and similar) first.
- **Lightroom** usually needs the file turned into a profile in Photoshop's Camera Raw first.

It is "inspired by", not a copy. The skill will not rebuild a preset or LUT that somebody sells. The files were tested in LightCraft and ffmpeg, not yet inside DaVinci Resolve, Premiere or Lightroom.

## The eight looks

Starting points, not filters. The agent may also use none of them.

| Look | Good for | Wrong for |
|---|---|---|
| `natural` | Good light already, documentary, food | Photos that need a mood |
| `vivid` | Markets, costumes, coloured stage light | Close skin, quiet moments |
| `film` | Travel memories, everyday street | White walls, deep black scenes |
| `golden` | Low sun, silhouettes, warm lamps | Overcast light, white clothes |
| `soft` | Friendly portraits, haze, calm | Hard light, gritty street |
| `dark` | One lit person or object in darkness | Bright, cheerful scenes |
| `night` | City lights, cool dark against warm lamps | Daylight |
| `bw` | Gesture, expression, shape, texture | Photos held together by colour |

## Use it with your AI tool

The agent has to run **on your computer**, because it needs LightCraft and your photo files. A normal chat website or phone app cannot use it. Pick an AI model that can look at pictures; without that it edits blind.

| Tool | How to call it |
|---|---|
| Claude Code (the app's Code tab, or the terminal) | `/photo-edit`, or just ask for a photo edit |
| Codex | `$photo-edit`, then your request |
| GitHub Copilot, Cursor, Gemini CLI | "Use the photo-edit skill", then your request |
| Any other agent that can run commands | "Read SKILL.md in the `.claude\skills\photo-edit` folder in my home folder and follow it" |

<details>
<summary><b>Extra step for Codex, Copilot, Cursor and Gemini CLI</b></summary>

<br>

Add a shortcut to the same folder, so there is only one copy to update:

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills"
```

```powershell
New-Item -ItemType Junction -Path "$HOME\.agents\skills\photo-edit" -Target "$HOME\.claude\skills\photo-edit"
```

The real folder is the one in `.claude\skills`. Do not delete it; the other is only a shortcut.

For Codex: run `codex login` first, and restart Codex after adding the shortcut. Always type the skill's name, because recent versions show the AI only the names of skills, not what they do. If it asks to change `taste.md`, say yes; that file is outside your photo folder.

</details>

<details>
<summary><b>Install Git and Python, check the setup, get updates</b></summary>

<br>

Open a new PowerShell window after installing these:

```powershell
winget install -e --id Git.Git
```

```powershell
winget install -e --id Python.Python.3.13
```

Check that everything works. It should print `selftest ok`:

```powershell
python "$HOME\.claude\skills\photo-edit\scripts\develop.py" --selftest
```

Get the newest version later. Your `taste.md` is kept outside the skill, so updating does not touch it. If you installed with `npx skills`, run `npx skills update -g` instead; if that copy is from 2026, first copy `taste.md` from the skill's folder to `.photo-edit` in your home folder, because back then an update deleted it.

```powershell
git -C "$HOME\.claude\skills\photo-edit" pull
```

</details>

## Edit your photos

1. **Make a folder for the results** and open your AI tool there.
2. **Say where the photos are and what you want.** Use the example in [Quick start](#quick-start).
3. **Let it work.** A full-size photo takes about half a minute.
4. **Open `_compare.jpg`.** The camera's picture is on the left, the edit on the right. After a second round, the previous version sits in the middle.
5. **Give plain feedback, one photo at a time:** "photo 3 is too dark", "skin looks red".
6. **Not sure it is better? Ask for the blind test.** Pick a side in `_blind.jpg` before it tells you which one is the edit.
7. **Finish with** "save what I said to the taste file".

| In your results folder | What it is |
|---|---|
| `your-photo.jpg` | The finished edit, full size |
| `_grid.jpg` | All finished photos together |
| `_compare.jpg` | Camera, previous version, new version |
| `_blind.jpg` | Camera and edit in random order |
| `_reference.jpg` | Your edit beside your reference photos, if you gave any |
| `your-photo-recommended.jpg` | What the agent would do instead, only if the reference did not work well |
| `_zoom.jpg` | Full-size squares, one row per photo: a dark area, then faces or hands |
| `_maskcheck.jpg` | Too bright on purpose, to show bad masks |
| `_previous` | Every older version, with its settings |

## Good to know

- **Any major camera brand.** LightCraft opens RAW files from Sony, Canon, Nikon, Fujifilm, Panasonic, Olympus, Pentax and Samsung, plus DNG and JPG. It edits a few newer types, such as Nikon High Efficiency, from the smaller picture stored inside the file.
- **RAW and JPG of the same photo?** Give only the photo's name and it uses the RAW.
- **Your taste stays with you.** `taste.md` is created in `.photo-edit` in your home folder the first time you use the skill. It is not part of the skill's folder, so updates do not delete it and it is not uploaded if you share your copy of the repo.
- **Your photos** are edited on your computer, but the AI has to see them to judge them, so pictures are sent to whichever AI service you use.
- **Different AIs give different results.** They follow the same rules but do not have the same eye.
- **The plain versions above** are simple, uncropped versions of the photos, not files straight from the camera.
- **Tested:** Claude Code with LightCraft 0.22.0 on Windows 11, and in Codex that it finds the skill and can run an edit inside its safety limits.
- **Not tested:** a full Codex conversation, Copilot, Cursor, Gemini CLI, RAW files from cameras other than Sony, newer LightCraft versions, Windows 10, Mac and Linux. On Mac and Linux, `lightcraft-cli` has to be on your PATH.

Skill documentation: [Claude Code](https://code.claude.com/docs/en/skills) · [Codex](https://learn.chatgpt.com/docs/build-skills) · [Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) · [Cursor](https://cursor.com/docs/skills) · [Gemini CLI](https://geminicli.com/docs/cli/skills/)

## License

The code and text are under the [MIT license](LICENSE): use, change and share them freely. The photos in `assets` are not included; they are © fahimisnthere, all rights reserved.

LightCraft is a separate, free program by [ArtCraft](https://getartcraft.com/apps/lightcraft). This project is not made or endorsed by them.

<p align="center"><sub>Photos: Bangkok, Sony A6400. Edited with this skill's workflow in <a href="https://getartcraft.com/apps/lightcraft">LightCraft</a>.</sub></p>
