# LightCraft settings reference

Tested with lightcraft-cli 0.22.0 on Windows (`C:\Program Files\ArtCraft\LightCraft\lightcraft-cli.exe`).
`controls` lists every slider with its range, `commands` every command. Set `PYTHONIOENCODING=utf-8` when printing them.

## Contents
Settings keys · Masks · Colour pop · Skin · Grain · Precise cut-out · Traps

## Settings keys
All go in a recipe as they are: `light{exposure,contrast,highlights,shadows,whites,blacks}`, `curve.master[{x,y}]` (0 to 1), `color{vibrance,saturation}`,
`mixer.{red,orange,yellow,green,aqua,blue,purple,magenta}.{hue,sat,lum}`, `grading.{shadows,midtones,highlights}{hue,sat,lum}` plus `balance`, `blending`,
`effects{clarity,texture,dehaze}`, `detail{sharpen_amount,sharpen_masking,nr_color,nr_luminance}`, `vignette{amount,midpoint,feather}`, `grain{amount,size,roughness}`,
`calibration{red_hue,red_sat,green_hue,green_sat,blue_hue,blue_sat}`.
Less used: `curve.{red,green,blue}` (points like `master`), `curve.{highlights,lights,darks,shadows,split_shadows,split_mid,split_highlights,refine_saturation}`, `grading.global{hue,sat,lum}`,
`detail{sharpen_radius,sharpen_detail,nr_detail,nr_color_detail,nr_color_smoothness}`, `vignette{roundness,highlights}`, `optics{distortion,vignetting,ca_red,ca_blue}`, `geometry{vertical,horizontal,rotate}`. Black and white: `"treatment": "bw"` plus `bw_mix{red,orange,yellow,green,aqua,blue,purple,magenta}`.

## Masks
Positions are fractions of the FULL uncropped frame, not of the crop.

Short form in recipes (oval): `{"oval": [cx, cy, rx, ry], "feather": 85, "outside": false, "exposure": 0.5, "saturation": -20}`.
Adjustments it takes: `amount, exposure, contrast, highlights, shadows, whites, blacks, temp, tint, saturation, clarity, texture, dehaze, hue, sharpness, noise, moire, defringe`.
- Subject lift: exposure +0.4 to +0.75, feather 85. Quieter surroundings: `"outside": true`, exposure -0.5 to -0.75, saturation -20.

Full form (anything else), also accepted in `masks`:
`{"name": "..", "adjust": {"amount": 100, "exposure": .4, "saturation": -20, "tint": -28, "temp": 16}, "invert": false, "components": [{"op": "add", "invert": false, "shape": {...}}]}`; `op` is add, subtract or intersect. Shapes:
- `{"kind": "linear", "start": {"x","y"}, "end": {"x","y"}}`
- `{"kind": "brush", "strokes": [{"auto_mask", "density", "erase", "feather", "flow", "size", "points": [{"x","y"}]}]}`: `size` acts roughly like a radius as a fraction of frame width
- `luminanceRange{lo,hi,lo_feather,hi_feather}`, `colorRange{refine,samples}`

## Colour pop
Vibrance 20, saturation 4 to 5, highlight grading sat 10 to 12, white balance +150 to +250 K and tint -9 to -10. Yellow sat 6 to 14, blue hue -25 sat 6 to 8, aqua sat 8 to 12, red hue 2 sat 8, green sat 0 to 2, magenta sat 5 to 14, purple sat -50 to -60.
Small lift for quieter photos: vibrance 10 to 12, saturation -4 to -5, raise only one or two key colours, and lower saturation in the skin mask to compensate.
Red turning hot pink: red hue up (+13), red lum down (-14), magenta hue strongly up (+70).

## Skin
- Look at the camera's own preview first: if it is smooth there, the blotches come from the edit.
- Set the light sliders to 0 and brighten with the curve, for example (0,.012) (.09,.115) (.265,.375) (.52,.625) (.8,.815) (1,.95).
- Skin mask: exposure .45 to .85, saturation -24 to -32, tint -28 to -34, temp +16. Long strokes past the edge of the skin, feather 100, so no stroke starts abruptly.
- Where the mask drains colour from something next to the skin, blend in a second render made without the skin mask.
- Negative clarity/texture plus noise reduction looks smeared; avoid.

## Grain
18 / size 25 is the base. "A bit grainier" was 46 / size 34. Check it at 1080 px wide, because shrinking hides grain.

## Precise cut-out
Only when an edge really has to be exact. Render a bright flat version, trace a polygon on gridded zooms, snap it with OpenCV GrabCut in a narrow band (about 9 px), soften with a guided filter, handle loose hair by brightness, then blend two LightCraft renders through that mask in Python. Slow, and easy to get right technically while the idea is wrong, so show a rough version and ask before doing it.

## Traps
- If an `.xmp` file sits beside the RAW, `render` starts from the edits in it, so an "unedited" render may not be.
- `photo.saveMetadataToFile` writes only LightCraft's own format, which Lightroom will not read as edits, and it writes next to the RAW. Do not use it on the card.
- An `object` mask shape is accepted but did nothing without the AI model.
- Three renders at once worked well.
- LightCraft draws near-black areas darker than the camera does, with no edit at all (one stage photo: 10% pure black from the camera, 18% untouched). Judge lost blacks against an untouched render, as `develop.py` does.
- Rotating with `angle` trims the frame to fit, so no blank corners appear.
- LightCraft ignores wrong setting names without an error, so `develop.py` refuses any name not listed above (full-form masks are not checked). `controls` spells some names differently from the file format (`calibration.redHue` there, `red_hue` in a file). To add a name, render with and without it, check that the picture changes, then add it here and to `SETTINGS` in the script.
