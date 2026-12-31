# Famous looks

What well-known looks have in common, in our own words, so they can be recreated by eye. No preset files, no copied settings, no copied text. An entry is a start, not an answer: the photo still decides.

Add an entry only with: links to the public pages it is based on, the date they were checked, and how sure we are. Mark a recipe "tested" only after it was rendered on at least two different photos and compared with the camera's picture.

| Field | What to write |
|---|---|
| Look | Name, who made it, link, free or paid, file type |
| Seen in | Links to the public pictures that were looked at |
| What it does | Darkest and brightest tone, contrast, each colour, warmth, grain |
| Suits / wrong for | Kinds of photo |
| Recipe | Our own settings, starting from a file in `looks/` |
| Certainty | Certain, likely or guess, with the date checked and whether the recipe is tested |

## Entries

### Inspired by Kodachrome 64 (Kodak slide film, no longer made)

- **Seen in:** the first 90 pictures in [Wikimedia Commons' Kodachrome category](https://commons.wikimedia.org/wiki/Category:Photographs_taken_on_Kodachrome_film), measured as small previews. Descriptions: [Picfair](https://focus.picfair.com/articles/get-the-classic-look-of-kodachrome-velvia-tri-x-and-more-with-free-presets) (free preset, not used here), [Presetpro](https://www.presetpro.com/?p=38528), [Wikipedia](https://en.wikipedia.org/wiki/Kodachrome).
- **What it does:** deep darks, a dark middle, brights that stop short of white, rich blue, fine grain. Typical scan: darkest 6, middle 37, brightest 91, colour 13 out of 100.
- **Sources disagree:** preset sellers call it warm. The scans had neutral darks and slightly cool brights, but many are landscapes with blue sky, and old scans shift in colour.
- **Suits:** hard sunlight, travel, one strong colour. **Wrong for:** stage light and dark scenes (faces went darker, no better than `vivid`), flat grey days (a guess).
- **Watch:** skin. The film's strong reds made a sunlit face and arm too red, so red and orange are held back here on purpose. For a photo without people, red can go up to about `"sat": 14`.
- **Certainty:** dark tones likely, exact colours a guess. Checked 29 Dec 2026. Tested on two photos: better than `natural` on a boy in sunlight, not on a band on stage.

Recipe, on top of `"look": "natural"`:

```json
{"light": {"contrast": 16, "highlights": -28, "shadows": -6, "whites": 4, "blacks": -14}, "curve": {"master": [{"x": 0, "y": 0.01}, {"x": 0.25, "y": 0.2}, {"x": 0.5, "y": 0.48}, {"x": 0.75, "y": 0.76}, {"x": 1, "y": 0.97}]}, "color": {"vibrance": 4, "saturation": 0}, "mixer": {"red": {"hue": 8, "sat": -6, "lum": 0}, "orange": {"hue": 4, "sat": -12, "lum": 10}, "yellow": {"hue": -4, "sat": 8, "lum": -2}, "green": {"hue": 8, "sat": -18, "lum": -12}, "aqua": {"hue": -4, "sat": -4, "lum": -8}, "blue": {"hue": -6, "sat": 4, "lum": -14}, "purple": {"hue": 0, "sat": -15, "lum": -6}, "magenta": {"hue": 6, "sat": 4, "lum": -6}}, "grading": {"shadows": {"hue": 235, "sat": 4, "lum": 0}, "midtones": {"hue": 0, "sat": 0, "lum": 0}, "highlights": {"hue": 215, "sat": 3, "lum": 0}, "balance": 0, "blending": 55}, "grain": {"amount": 10, "size": 20, "roughness": 45}}
```

### Inspired by CineStill 800T (film for tungsten light), colour only

- **Who, price:** CineStill, a paid film (about $12 to $18 a roll), so there is no preset file.
- **Seen in:** [35mmc](https://35mmc.com/08/07/2020/cinestill-800t-filmstock-feedback), [Kelsey Smith](https://kelseysmithphotography.squarespace.com/blog/cinestill-800t-film-review-night-photography) (also sells presets), [Unique Photo](https://www.uniquephoto.com/photoinsider/cinestill-800t-profile-tungsten-film-halation-glow-and-night-streets) (shop). Their descriptions were read; the pictures were not judged by eye.
- **What it does:** halos around lamps, usually red; balanced for warm bulbs, so daylight turns blue; neon red, blue and green stand out; warm skin; fine grain. No page described the dark tones or contrast, so those settings are our guess.
- **Not in this recipe:** the halos. LightCraft has no glow setting, so do not promise them.
- **Suits:** night and stage light that is too orange. **Wrong for:** daylight (cooler greens, no better than `natural` on a boy in sunlight), photos wanted for the glow itself.
- **Per photo:** white balance. For stage or bulb light start at `"wb": [-600, 4]`; in daylight leave it alone. In dark photos (ISO 1000 and up) add `"detail": {"nr_luminance": 45}`.
- **Certainty:** glow and blue daylight certain, fine grain likely, our colours a guess. Checked 29 Dec 2026. Tested on two photos: better than `vivid` on a band on stage (less orange, cleaner darks), not better on the boy. Night streets not tested.

Recipe, on top of `"look": "natural"`:

```json
{"light": {"contrast": 6, "highlights": -30, "shadows": 6, "whites": 2, "blacks": -6}, "curve": {"master": [{"x": 0, "y": 0.025}, {"x": 0.25, "y": 0.23}, {"x": 0.5, "y": 0.5}, {"x": 0.75, "y": 0.77}, {"x": 1, "y": 0.97}]}, "color": {"vibrance": 6, "saturation": -4}, "mixer": {"red": {"hue": -4, "sat": 8, "lum": 0}, "orange": {"hue": 0, "sat": -6, "lum": 6}, "yellow": {"hue": -10, "sat": -18, "lum": 0}, "green": {"hue": 30, "sat": -24, "lum": -8}, "aqua": {"hue": -6, "sat": 10, "lum": -4}, "blue": {"hue": -10, "sat": 8, "lum": -6}, "purple": {"hue": 0, "sat": -10, "lum": 0}, "magenta": {"hue": 6, "sat": 0, "lum": 0}}, "grading": {"shadows": {"hue": 205, "sat": 14, "lum": 0}, "midtones": {"hue": 200, "sat": 3, "lum": 0}, "highlights": {"hue": 20, "sat": 8, "lum": 0}, "balance": 0, "blending": 55}, "grain": {"amount": 18, "size": 22, "roughness": 50}}
```

### Inspired by bleach bypass (a film lab trick that leaves the silver in the film)

- **Who, price:** a free technique with no single maker, so there is no preset file.
- **Seen in:** descriptions only, at [Wikipedia](https://en.wikipedia.org/wiki/Bleach_bypass) and [PremiumBeat](https://www.premiumbeat.com/blog/color-grading-bleach-bypass-look-in-davinci-resolve/) (a digital imitation). Example pictures were not judged by eye.
- **What it does:** much more contrast, faded colour, rich blacks, brights that can lose detail, stronger grain. Neither page says anything about warmth or single colours.
- **Not in this recipe:** crushed blacks and lost brights. Stronger versions turned the stage photo's shadows solid black, so detail is kept here.
- **Suits:** strong or ugly stage colour, gritty subjects in hard light. **Wrong for:** sunsets (the warm sky went dull) and dark stage photos, where shadows turn solid black. **Probably wrong for (a guess):** food, soft portraits, faces already deep in shadow.
- **Per photo:** exposure and white balance. In dark photos (ISO 1000 and up) zoom to 100% and check for noise.
- **Certainty:** more contrast and less colour certain, grain likely, our settings a guess. Checked 31 Dec 2026. Tested on six photos: a band on stage (calmer red and orange than `vivid`, more punch), a boy in sunlight (grittier than `natural`, with cooler faded colour; a matter of taste), and four compared with `natural`: two singers in blue light (clearly better), a guitarist in orange light on a dark stage (calmer colour, but pure black rose from 18% to 28%), an indoor market (held up well) and a sunset (worse).

Recipe, on top of `"look": "natural"`:

```json
{"light": {"contrast": 30, "highlights": -24, "shadows": 6, "whites": 12, "blacks": -6}, "curve": {"master": [{"x": 0, "y": 0.005}, {"x": 0.25, "y": 0.19}, {"x": 0.5, "y": 0.5}, {"x": 0.75, "y": 0.81}, {"x": 1, "y": 0.99}]}, "color": {"vibrance": 0, "saturation": -48}, "effects": {"clarity": 16, "texture": 8}, "grain": {"amount": 24, "size": 28, "roughness": 55}}
```

### Inspired by Kodak Portra 400 (Kodak colour film for portraits)

- **Who, price:** Kodak, a paid film (about $24 a roll), so there is no preset file.
- **Seen in:** descriptions only, at [Digital Camera World](https://www.digitalcameraworld.com/uk/reviews/kodak-portra-400-35mm-film-review), [Casual Photophile](https://casualphotophile.com/2015/06/12/film-profile-kodak-portra-400/) and [Fstoppers](https://fstoppers.com/film/unofficial-film-film-look-long-term-review-kodak-portra-400-502260). Example pictures were not judged by eye.
- **What it does:** flattering, slightly warm skin, soft darks that keep detail, brights that hold, very fine grain.
- **Sources disagree:** some call the colours strong, others muted. This recipe keeps blue fairly strong and quietens green.
- **Suits:** portraits, people in daylight, bright streets, light skin that looks pink. **Wrong for:** night and orange lamps (the dark sky got lighter and the night feeling weaker). Not tested on stage photos; one reviewer failed with the film under artificial light.
- **Per photo:** exposure. The film is known for a bright look: start at `"exposure": 0.3`, and less if the photo is bright already.
- **Watch:** darker skin. More warmth than this turned it orange, and lifted blacks with paler colour made it flat, so do not push either.
- **Certainty:** fine grain and slight warmth certain, flattering skin and soft darks likely, our settings a guess. Checked 31 Dec 2026. Tested on five photos: a light-skinned girl (cheek clearly less pink than `natural`), a man with dark skin at a market (face easier to see, skin a little warmer), a bright street (shadows more open), a boy in sunlight (softer skin and greens) and a snowy street at night (slightly worse). Closest to `soft`, with warmer skin and more contrast; part of the difference is simply that it is brighter.

Recipe, on top of `"look": "natural"`:

```json
{"light": {"contrast": 4, "highlights": -45, "shadows": 20, "whites": 6, "blacks": 2}, "curve": {"master": [{"x": 0, "y": 0.03}, {"x": 0.25, "y": 0.255}, {"x": 0.5, "y": 0.54}, {"x": 0.75, "y": 0.8}, {"x": 1, "y": 0.98}]}, "color": {"vibrance": 8, "saturation": 0}, "mixer": {"red": {"hue": 10, "sat": -8, "lum": 6}, "orange": {"hue": 3, "sat": -10, "lum": 12}, "yellow": {"hue": -8, "sat": -14, "lum": 6}, "green": {"hue": 18, "sat": -24, "lum": 2}, "aqua": {"hue": -6, "sat": -14, "lum": 8}, "blue": {"hue": -18, "sat": -8, "lum": 4}, "magenta": {"hue": 8, "sat": -14, "lum": 4}}, "grading": {"shadows": {"hue": 190, "sat": 6, "lum": 0}, "midtones": {"hue": 40, "sat": 9, "lum": 0}, "highlights": {"hue": 46, "sat": 12, "lum": 0}, "balance": 0, "blending": 55}, "grain": {"amount": 10, "size": 18, "roughness": 40}}
```
