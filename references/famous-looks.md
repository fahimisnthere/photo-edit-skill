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
