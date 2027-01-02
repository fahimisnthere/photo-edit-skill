---
name: photo-edit
description: Pick, crop, colour-edit and retouch real photos (RAW or JPG) with LightCraft, deciding for each photo which edit suits it (natural, vivid, film, golden, dark, night, soft, or black and white). Use whenever the user wants a photo edited, graded, cropped, brightened or made "aesthetic", wants skin tone fixed, colours to pop, grain, masking, a before/after, or a photo set or grid for Instagram, or gives a reference photo ("make it look like this"), names a photographer, film or famous preset to copy, has a LUT (.cube) or preset file, wants to make their own LUT from pictures they like, or mentions LightCraft, Lightroom, a preset, ARW/RAW files or photos on an SD card, even if they name no tool. Not for editing video, illustrations or generating images.
---

# Photo edit

Edit photos the way a careful photographer would: look at the photo, decide what it is about, then choose the edit that serves it. There is no house look: every photo gets its own decision, not one favourite style. The user judges with their eyes, so look at every render yourself before showing it.

## Rules that protect the photos

- RAWs are only ever read. Render straight from the card; do not copy them to the laptop unless asked. Never write into the RAW folder.
- Keep the previous version when replacing an edit. People often go back to the first version; `develop.py` moves old files to `_previous` for this.
- LightCraft's AI masks need a 3.4 GB download. Never start it without asking, and offer it only if an edit truly needs it.

## Workflow

0. **Read `~/.photo-edit/taste.md` first** (`~` is the home folder; the file is kept there so that updating the skill cannot delete it). It is what this user has said about past edits, and it beats the looks and general advice below. If it does not exist, create it as a copy of `taste.md` in this skill's folder, where older versions kept it, or of `taste.template.md` if that is not there either. Never overwrite an existing one. Then carry on; do not hold up the edit with questions about style.
1. **Choose.** View the camera previews on a contact sheet. Prefer one clear subject, good light and a gesture. A set needs variety: people, places, detail, night, wide and close. Say why the weak ones are out, including the user's own picks when one is weak.
2. **Frame.** Crop to what the photo needs, at any shape; do not cut to an Instagram size unless asked. Cut only what weakens the picture (dead space, a distracting edge, a half person), keep hands, feet and the thing the subject is looking at, and stop there. If the surroundings tell the story, keep the full frame. Try two or three crops side by side when unsure, and say in a few words why you chose one. If a horizon, wall or pole looks tilted, level it with `"angle"`; the script suggests a number, but its guess is often wrong, so keep it only if the result looks right.
3. **Decide.** Read `references/deciding.md` and answer its questions for this photo. Pick a starting look from `looks/`, or none, and write the reason in the recipe as `"why"`. The script refuses a photo with no look chosen, so that nothing gets a style by default. Unsure between two: render both small and compare. RAW files often need brightening (the Sony photos this was built on took up to +1.1 exposure), but judge each photo.
   If the user gave reference photos, follow "Reference photos" below before choosing. For a famous look, preset or LUT, follow "Famous looks, presets and LUTs".
4. **Skin.** Zoom in on faces and hands. Fix skin before adding colour.
5. **Colour and light.** Push colour only where colour is the subject. Then guide the eye: subject slightly brighter, distractions darker and quieter. The look alone is never the finished edit.
6. **Check** the list below and fix, following "When to stop". Then show the user a before/after.
7. **Finish.** Show `_grid.jpg`, give the reason for each choice in one line so the user can disagree with it, say where the files are, and say what you did not check.
8. **Remember.** When the user reacts, add it to `~/.photo-edit/taste.md` in the same turn, following the rules at its top.

## Run it

```
python <this skill's folder>/scripts/develop.py RECIPES.json OUTDIR [photo-id ...]
```

The docstring in the script shows the recipe format. It writes the JPGs, `_grid.jpg` (all photos, uncut, in their own shapes), `_compare.jpg` (camera's own picture | previous | new), `_blind.jpg`, `_maskcheck.jpg` and, with references, `_reference.jpg`. It also prints `CHECK` lines about lost blacks and whites, a darkened middle, noise and tilt: act on each one or say why not. Naming only one id re-renders only that photo. Full size takes about half a minute per photo, so put `"size": 1600` in the recipe while trying things and remove it for the final. Keep the recipe file next to the results so later changes are one-line edits.

For slider names, mask formats, colour-pop and skin numbers, and the precise cut-out method, read `references/settings.md`. `examples/` holds the full settings of 12 finished photos; start from the one with the closest light. `examples/decisions.json` is a recipe with six very different photos and the reason for each edit.

## Reference photos

A reference shows what the user means better than words do. It is for when they already know what they want. It is not proof that the result will be good, so follow it, then judge it.

1. **Look at each one** and say in a line what makes it work: light, contrast, colour, crop or mood. If the user said what they like about it ("only the colours"), use only that. If not, take light and colour, and say so. With several, look for what they share; if they pull in different directions, match each photo to the reference closest to it.
2. **Say what cannot be copied.** Light direction, time of day, weather and what is in the frame are not edits. If the reference depends on one of those, tell the user, and take the part that does fit.
3. **Put the files in the recipe** as `"refs": ["C:/path/a.jpg"]`, at the top for every photo or inside one photo (`[]` for none). Crop a screenshot to the picture itself first, in a copy, because app bars and borders spoil the numbers. A picture you can see but have no file for can guide you, but cannot be measured.
4. **Read the result.** The script prints darkest, middle, brightest, colour and warmth: before, now and in the reference. `REF` marks a gap over 5. Close it only if it fits the scene: a night photo should not reach the middle of a beach photo. With several references you get a range; a wide one means they disagree, so passing it proves little. Then open `_reference.jpg` (edit first, references after it); your eyes decide, not the numbers.
5. **Judge it honestly.** Matching the reference is not the goal; a good photo is. Ask: is the subject still the first thing seen, is skin natural, is detail kept, does the mood suit what is happening, and is it better than the camera's picture and than the edit you would have chosen without the reference? If yes, say so and stop; do not invent an alternative.
6. **If not, recommend something better.** Keep the reference version, because the user asked for it, and make one version of your own: only the part of the reference that works, or a different direction. Add it to the recipe as a second photo with the same `"raw"` and `"refs"`, a name ending in `-recommended`, and its own `"why"`, so that `_reference.jpg` shows both. Tell the user in plain words what is wrong with the first, what you changed, and which one you would pick. If the real problem is the pair, say which of their other photos suits this reference, or what kind of reference would suit this photo. One recommendation, not a menu.

The user chooses. If they keep the reference version, finish that one without arguing. Either way, log the choice in `taste.md`.

The other checks still count. Skin stays natural and highlights keep detail even if the reference breaks both. A reference beats `taste.md` for this request only; add it to `taste.md` (what they liked, and where the file is) only if they say it is how they want their photos in general.

References are optional: never hold up an edit to ask for one. Do ask when the user has turned down the style of a photo twice, because one example then saves more guessing. For a link, ask for the file or a screenshot. References are often other people's photos, so keep them and `_reference.jpg` out of anything that is posted or pushed.

## Famous looks, presets and LUTs

1. **Do they have the file?** If yes, use the real thing: `"preset": "C:/path/file.xmp"` in the recipe (.xmp, .lrtemplate, .lcpreset or .cube), with `"preset_amount"` from 0 to 200. Correct exposure and white balance in the recipe as usual; it goes on top. The script says what LightCraft could not carry over. Lightroom film profiles often do not come along, so compare with the seller's own pictures before calling it the same look. A LUT made for flat video footage (S-Log, V-Log, LogC, C-Log) is far too strong on a photo: say so, then lower the amount or ask for the Rec.709 version.
2. **No file?** Recreate the look. Start from `references/famous-looks.md`. If it is not there, look at several public pictures by that person, write down what they share (darkest and brightest tone, contrast, how each colour is bent, warmth, grain, usual light), and build it from the nearest look. Call it "inspired by", never "the same as". Much of a famous look is the light and the subject, which no preset gives.
3. **Not sure? Ask once.** One short question, only if the answer changes the edit: which of their styles, colour or black and white, do you own the preset? Offer your best guess as the first option. If the user does not answer, use the guess and say so.
4. **Not good on this photo?** Judge it like a reference: keep the version they asked for and add one `-recommended`, with the reason.

Paid presets are somebody's work. Never look for leaked copies, never add a bought file or its settings to a repo, and do not rebuild a product by extracting its colour table from the seller's before and after pictures. Say where it is sold instead. Recreating a style by eye is fine. **To make the user's own LUT,** from pictures they like or from an edit they want to reuse, follow `references/make-lut.md`.

## Check before showing

- **Better than the camera?** In `_compare.jpg` the left picture is what the camera made by itself. The edit has to be clearly better, not just different. Look for what it lost: a face that was easier to see, a colour that changed, a softer sky.
- **Noise:** the looks barely remove any. In dark photos (ISO 1000 and up) that were brightened, look at the dark, smooth square in `_zoom.jpg` (full size; render without `"size"`). On an ISO 1250 stage photo, `nr_luminance` 50 cleaned it and 80 smeared the hair. Grain added on purpose is not noise.
- **Brightness:** white shirts, sky and skin highlights keep detail. A bright curve also washes out colour, so "overexposed" and "colours don't pop" often have one cause.
- **Skin:** natural at 100% (`"zoom": [[x, y]]` puts faces and hands in `_zoom.jpg`), no red cast, no blotches, no plastic smoothing.
- **Colour cast:** grey stone, white cloth and clouds look neutral, not purple. Red stays red, not hot pink.
- **Masks:** open `_maskcheck.jpg` (deliberately too bright and too colourful). Any halo, dark blob, hard start of a stroke or patch of different colour means the mask is not done.

## When to stop

1. Round one is a complete edit. Round two fixes the faults the checks showed. Round three is only for something still broken (skin, halos, lost detail) or something the user asked for.
2. Then run `--pullback` once. It shows the edit beside a version 15% weaker. If the weaker one looks as good, use it: put `"strength": 0.85` in the recipe. Skip this for skin repairs, since weakening the mask brings the fault back.
3. Deliver the best version, not the newest. Every earlier one is in `_previous` with its settings.

You made the edit, so you are a poor judge of it. If you can start a helper with a clean context, first give it only `_blind.jpg` and ask: "In each pair, which side is the better photo, and what visible fault does the other have?" Do not name the edit, the look or your reasons, and tell it to open no other file. If it prefers the camera's picture, look again and fix only faults you can see, within the three rounds. Skip black and white. The user still decides. For photos that matter, show the user `_blind.jpg` and ask which side they prefer, before telling them which is the edit (answers are in `_settings/_blind_answers.txt`). If they pick the camera's picture, say so plainly, rework the edit and log it in `taste.md`. Do this for one or two photos, not a whole set; it cannot hide a black and white edit.

## What went wrong before, and why

| Complaint | Cause | What works |
|---|---|---|
| Skin red and blotchy | Red light bouncing off a train, then exposure pushed hard on dark skin | Brighten with the curve; skin mask with less saturation, tint toward green, slightly warmer, modest exposure |
| Overexposed, dull colour | Curve too bright, whole-photo saturation cut | Lower the curve, then raise only the key colours |
| Purple stones and sky | Extra colour also lifts the hidden magenta | White balance tint -9 to -10, a little warmer, keep purple muted |
| Masks are visible | Big soft brush circles round a person | Wide soft ovals for light, or a precise cut-out for edges; nothing in between |
| The edit feels forced | Blackened background and an added glow | Light must come from where it does in the photo. If the photo has no strong idea in it, leave it simple |

So be sparing: a clever effect on a good photo usually makes it worse. If the user asks for "something cool" and nothing fits, say no and why.

## Lightroom

`looks/film.xmp` is the `film` look as a Lightroom preset; the other looks have none yet. It leaves out what is per photo (exposure, white balance, crop and masks). In Lightroom Classic, import it from the Presets panel. It was checked only by loading it in LightCraft, where it matches `film.json`; it has not been opened in Lightroom, and Lightroom develops colour differently, so expect to adjust it. Tell the user this when handing it over. Per-photo edits for Lightroom are given as slider values to type in. If `film.json` changes, update `film.xmp` to match.

## Posting

Only if the user asks for a post-ready size: look up the current limits, and make it as a separate copy so the free crop stays the master. Otherwise mention, at most once, that an app may trim an unusual shape.
