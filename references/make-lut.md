# Make the user's own LUT

For "make a LUT from these pictures" or "save this look so I can use it elsewhere". A LUT is one file that changes colours and brightness the same way in every photo or video.

## First

- **Ask for 3 to 10 pictures** with the same look but different places and light. From one picture nobody can tell the edit from the light, the place or the clothes; say so, and call a LUT made from one a guess.
- **Whose pictures?** Learning a style by eye from pictures the user has is fine. Do not rebuild a preset or LUT that is for sale from its before and after pictures, and do not put its name or the photographer's name on the file. Never post or push the pictures. A recipe with `"preset"` is refused, because that LUT would copy somebody's file.

## Steps

1. **Find what the pictures share.** Look at them side by side: how deep the darks are, how bright the lights, the tint of each, how strong colours are, and where green, blue and skin go. Ignore what only one picture has. If they share little, say that they are two looks and ask which one.
2. **Build it** on at least two of the user's own photos that differ (one sunny, one dark; one with skin), with the pictures as `"refs"`. Give both photos the same settings, from `natural` or the nearest look. White balance, exposure, crop and masks belong to one photo, so leave them out. `REF` numbers are a guide, not a target: a dark reference must not make a sunny photo dark.
3. **Save it:**

   ```
   python <this skill's folder>/scripts/develop.py --lut RECIPES.json OUTDIR/my-look.cube photo-id
   ```

   Any photo in the recipe that has the look will do. The script never replaces an existing file, so use a new name for a new version. It prints what the LUT leaves out.
4. **Test the file itself,** not the recipe: put it in a new recipe as `"look": null, "preset": "C:/path/my-look.cube"`, on the same photos and on two or three it has never seen. Look at skin, a clear sky (bands), pure colours and deep shadows. If skin or one colour breaks, soften that setting and save again. Three rounds at most.
5. **Hand it over** with the test picture, what it suits, what it ruins, and the notes below that apply.

## What to tell the user

- **It is a little flatter than the edit.** A LUT cannot hold grain, clarity, sharpening, noise reduction, a vignette, masks, crop or white balance. The highlights and shadows sliders are only close: they look at the surroundings, a LUT cannot. In our test on three photos the average difference was 1 to 4 steps out of 255, but a few small bright spots were off by up to 63. With both sliders at 0 the worst was 7.
- **Correct exposure and white balance first,** then add the LUT. If it feels too strong, try it at 50 to 80%.
- **Video:** it expects normal-looking (Rec.709) footage. Flat footage (S-Log and similar) must be converted to Rec.709 before it.
- **DaVinci Resolve:** Project Settings, Color Management, Open LUT Folder; put the file there, then Update Lists. Checked only by reading, not in Resolve.
- **Lightroom:** it usually needs one more step. In Photoshop's Camera Raw, make a profile that holds the LUT, then import that profile in Lightroom. Not tested here.
