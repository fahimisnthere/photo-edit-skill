# Deciding the edit

Studied from the spoken text (captions) of 15 YouTube lessons plus articles, then tested by rendering 10 different photos in every look. These are working rules, not laws; the photo wins.

## Read the photo first
Answer these in one line each before touching a slider:
1. **Subject:** what should be seen first? If a stranger could not tell in a second, crop and light come before colour.
2. **Feeling:** what was happening, and what should it feel like? This decides everything after it.
3. **Light:** soft, hard, from one side, from behind, coloured stage light? Strengthen the light that is there. Flat grey light cannot be turned into golden hour.
4. **Colour:** is colour the reason the photo works, only support, or a distraction?
5. **Distractions:** bright corners, strong colours, half people. Crop them, or make them darker and less colourful.

Then write one sentence: "This is about ___, so it should feel ___, so I will ___." Put it in the recipe as `"why"`. If the sentence would fit any photo, look again.

## Choose a starting point

| Look | Suits | Wrong for |
|---|---|---|
| `natural` | Good light already, documentary, food, people in even light | Photos that need a mood |
| `vivid` | Colour is the subject: markets, costumes, coloured stage light | Close skin, quiet moments |
| `film` | Nostalgia, travel memories, everyday street | White walls (turns them beige), deep black scenes (turns black grey) |
| `golden` | Real low sun, silhouettes, warm lamps | Overcast light, blue subjects, white clothes |
| `dark` | One lit person or object in darkness | Bright, cheerful scenes |
| `night` | City lights, cool dark against warm lamps | Daylight, faces lit by the cool part |
| `soft` | Friendly portraits, light backgrounds, haze, calm | Hard light, gritty street |
| `bw` | Gesture, expression, shape, texture; or colours that only distract | Photos where colour was the only thing separating subject from background |
| `null` | Already finished, or none of the above | |

Looks are deliberately mild and several can look alike. Crop, light on the subject, and colour or no colour change a photo far more than which look is picked. Never stop at the look.

**Test for black and white:** render it and check that the subject still stands out by brightness alone. Use it because the moment suits it, not to rescue a bad file: a badly exposed, noisy colour photo gives a poor black and white too. `bw_mix` sets how bright each original colour becomes.

**When two directions are both fair,** render both small (`"size": 900`), look at them side by side, choose one, and say why. Show the user both only when it is really a matter of taste.

**A set or portfolio:** choose per photo, then view them together. Too many styles in one set looks like several photographers. Keep to about two families (for example one colour treatment plus black and white) unless the user wants variety.

## Then edit in this order
1. Crop. Tight enough to be clear, but leave the surroundings that tell the story.
2. Correct brightness and white balance. In portraits judge them on the skin only, and bring the background back afterwards.
3. The look.
4. Colour: change brightness of a colour before its saturation; darker blue or green looks richer without looking fake. Opposite colours (blue and orange) give energy, neighbouring colours give calm. If two colours fight, quieten one.
5. Light: subject a little brighter, surroundings a little darker, following the real direction of the light.
6. Look again with fresh eyes, small and at 100%. If the editing is noticed before the subject, halve it.

## By kind of photo
- **Portrait:** skin first, then soft surroundings. Darker skin usually wants slightly warm white balance; pushing exposure turns it orange, so lift with the curve and cut orange saturation only a little, or it goes grey.
- **Stage:** decide whether the coloured light is the show or in the way. In the way: white balance, then `calibration` (red hue warmer, blue saturation down), then a light warm grade. Skin tone is the target. Still in the way: black and white if the moment is strong.
- **Street:** one clear subject; quieten signs and bright edges.
- **Landscape and boats:** contrast must fade with distance. Never sharpen or darken far hills as hard as the foreground.
- **Night:** keep black black. Lifted shadows only show noise and empty detail.
- **Detail and flowers:** darken and calm the background instead of brightening the subject.

## What testing taught us
Seen in our own test photos, not read somewhere. Few photos each, so a hint, not a law.
- **Pink or blotchy light skin:** turn red and orange a little towards yellow (hue +3 to +10), lower both by about 10, brighten orange by about 12, and add a light warm tint to the middle tones. It calmed a pink cheek without greying it. (One portrait, 31 Dec 2026)
- **Darker skin:** strong warm tints turn it orange, and lifted blacks with paler colour make it flat. Use about half the warmth and keep the blacks down. (One portrait, 31 Dec 2026)
- **Comparing two versions:** make them equally bright first. About half of what made a new look seem better was only that it was brighter. (Three photos, 31 Dec 2026)
- **Orange street lamps at night:** go easy on warmth and lifted shadows; they turned the dark sky into brown haze. (One photo, 31 Dec 2026)
- **Before showing a first edit,** look for three things ours missed: skin a little too pink, a green tint on pale walls, a face slightly too dark. (Two photos, 31 Dec 2026)
- **Cool look with a face in the photo:** stay near -150 white balance. At -350 and more, with blue grading, a nose that was already pink got pinker and river water turned far too blue. At -150 the skin held, but the look hardly differed from `natural`. (One light-skinned face, one river, 31 Dec 2026)
- **Cross-processed feel (hard contrast, green-blue shadows, pale yellow brights):** check the darks and pale greys. A strong version took pure black from 5% to 18% in a dim restaurant (the normal edit stayed at 5%) and turned sunlit grey pavement yellow. It made a warm face in low sun more orange. (Four photos, 31 Dec 2026)
- **Deep cinema-print contrast (inspired by Kodak 2383 film: deep darks, blue-green shadows, warm brights):** on a dim photo, check faces and dark detail. It took the middle tone from 29 to about 22 on musicians at night, whose faces lost shadow detail, and from 17 to about 10 in a forest, where yellow-greens turned towards lime. (Four photos, 2 Jan 2027)
- **One red thing in a quiet street (inspired by Saul Leiter):** do not darken the whole photo to make it stand out. Darker versions with the other colours muted also dulled the red (umbrellas, a shirt, a bush) and turned shaded trees nearly black; the mild one hardly differed from the normal edit. (Three photos it should suit, 2 Jan 2027)

## Where the teachers disagree
- **White balance:** some always neutralise it, others leave it "wrong" on purpose for mood. Here: correct first so that skin is right, then tint on purpose.
- **Local masks:** some use many, one avoids them because the eye notices wrong contrast. Here: few, large and soft, because visible masks are the quickest way to spoil a photo.
- **Clarity:** one uses it only below zero, another likes a little in black and white. Here: about -12 to 0 for skin and haze, up to +10 in black and white.
- **Presets:** good for a start, bad as an answer.

## Lessons
That Icelandic Guy (youtu.be/oiuxFOfznaM, wzcScb2_DkY, QTuOH1yzFOM) · James Popsys (eUbzmWfQFmk) · Sean Dalton on colour (emaR4xaHFo4, muXeSghtLwE) · Simon d'Entremont on cropping and masks (QmX13ycSzP4, tGXNrXU8WlI) · Walk Like Alice on black and white (bnP2azVNMIc) · Zac Watson on street and portraits (kGG6y_LYLH0, uzSqexeNtNo) · Anthony Gugliotta on night street (y5HGHa-X6Fw) · Tommy Omolabi on dark skin (lIcslCWL2II) · Kosta Bratsos on cinematic mood (HXmcv5jvJZ8) · Darkroom Zen on concert light (_R2cUv61s7I)
