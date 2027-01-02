"""Develop RAW or JPG photos with LightCraft from a recipe file. The originals are only read, never copied or changed.

usage: python develop.py RECIPES.json OUTDIR [photo-id ...]
       python develop.py --pullback RECIPES.json OUTDIR [photo-id ...]
       python develop.py --lut RECIPES.json OUT.cube photo-id
       python develop.py --selftest

RECIPES.json: {"raw_dir": "D:/DCIM/100MSDCF", "photos": {"_DSC5529": {
    "name": "01-temple", "look": "film", "why": "hazy reflection, soft light, should feel like a memory", "wb": [150, -14], "crop": [0, 0.12, 0.88, 0.90],
    "light": {"exposure": 0.85}, "masks": [{"oval": [0.26, 0.45, 0.28, 0.5], "exposure": 0.6}]}}}
crop is [left, top, right, bottom] as fractions of the frame, any shape. "size" (long edge in pixels) is optional; without it the photo keeps full resolution.
wb is a shift from the camera's own white balance. "look" is a file name in looks/, chosen per photo (null starts from zero); everything else is added on top of it. "why" is a note for people.
"refs" (optional) is a list of reference photos, for all photos or inside one photo ([] for none). Each edit is then measured against them and shown beside them in _reference.jpg.
"preset" (optional) is a preset or LUT file the user has (.xmp, .lrtemplate, .lcpreset or .cube), "preset_amount" its strength from 0 to 200 (default 100); the rest of the recipe goes on top.
"zoom" (optional) is a list of [x, y] points, as fractions of the full frame, for faces and hands to show at full size.
"strength" (default 1) scales colour, effects, contrast, masks and the preset together; exposure, curve and white balance stay. "angle" levels the photo.
Writes OUTDIR/<name>.jpg, _grid.jpg, _compare.jpg (camera's own picture | previous | new), _blind.jpg (camera and new in random order, answers in
_settings/_blind_answers.txt), _maskcheck.jpg, _zoom.jpg (unshrunk squares, one row per photo: a dark smooth area, then the "zoom" points); the previous version and its settings go to OUTDIR/_previous. Prints what the edit lost against an untouched render.
--pullback changes no finished photo; it writes _pullback.jpg (now | 15% weaker).
--lut saves the colour and contrast of one photo's recipe as a LUT for other photos and video. It prints what a LUT cannot hold.
"""
import contextlib, copy, io, json, math, random, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageChops, ImageEnhance, ImageOps, ImageStat

CLI = shutil.which("lightcraft-cli") or r"C:\Program Files\ArtCraft\LightCraft\lightcraft-cli.exe"
LOOKS = Path(__file__).parent.parent / "looks"
OURS = {"name", "raw", "wb", "crop", "size", "look", "why", "masks", "flip_v", "angle", "strength", "refs", "preset", "preset_amount", "zoom"}
PICTURES = (".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp")
PHOTOS = (".arw", ".cr2", ".cr3", ".nef", ".nrw", ".raf", ".orf", ".rw2", ".pef", ".srw", ".rwl", ".iiq", ".dng", ".heic", ".heif", *PICTURES)  # RAW first: it wins over a JPG of the same name
STYLE = ("color", "mixer", "bw_mix", "grading", "effects", "calibration", "vignette", "grain")
IN_LUT = ("treatment", "light", "curve", "color", "mixer", "bw_mix", "grading", "calibration")  # what depends only on a pixel's own colour
LUT_SIZE = 33
NOT_AMOUNTS = {"balance", "blending", "size", "roughness", "midpoint", "feather"}


# Every setting name a recipe may use (listed in references/settings.md). LightCraft silently ignores any other name.
COLOURS = "red orange yellow green aqua blue purple magenta".split()
keys = lambda names, under=None: dict.fromkeys(names.split(), under)
SETTINGS = {
    **keys("treatment"),
    "light": keys("exposure contrast highlights shadows whites blacks"),
    "curve": keys("master red green blue highlights lights darks shadows split_shadows split_mid split_highlights refine_saturation"),
    "color": keys("vibrance saturation"),
    "mixer": dict.fromkeys(COLOURS, keys("hue sat lum")),
    "bw_mix": dict.fromkeys(COLOURS),
    "grading": {**keys("shadows midtones highlights global", keys("hue sat lum")), **keys("balance blending")},
    "effects": keys("clarity texture dehaze"),
    "detail": keys("sharpen_amount sharpen_radius sharpen_detail sharpen_masking nr_color nr_color_detail nr_color_smoothness nr_luminance nr_detail"),
    "vignette": keys("amount midpoint roundness feather highlights"),
    "grain": keys("amount size roughness"),
    "calibration": keys("red_hue red_sat green_hue green_sat blue_hue blue_sat"),
    "optics": keys("distortion vignetting ca_red ca_blue"),
    "geometry": keys("vertical horizontal rotate"),
}
MASK = keys("oval feather outside name amount exposure contrast highlights shadows whites blacks temp tint saturation clarity texture dehaze hue sharpness noise moire defringe")


def unknown(d, known, at=""):
    """The first setting name in d that is not known, as a line saying what to use instead; None if all are known."""
    for k, v in d.items():
        if k not in known:
            return f"{at}{k} is unknown; use {', '.join(known)}"
        if isinstance(v, dict) and known[k] and (found := unknown(v, known[k], f"{at}{k}.")):
            return found


def check_names(pid, p):
    found = unknown({k: v for k, v in p.items() if k not in OURS}, SETTINGS)
    for m in p.get("masks", []):
        if "components" not in m:  # full LightCraft masks are not checked
            found = found or unknown(m, MASK, "masks.")
    if found:
        sys.exit(f"{p.get('name', pid)}: {found}")


def merge(a, b):
    for k, v in b.items():
        a[k] = merge(a[k], v) if isinstance(v, dict) and isinstance(a.get(k), dict) else v
    return a


def mask(i, m):
    if "components" in m:  # already a full LightCraft mask
        return {"on_photo": True, "visible": True, "invert": False, "name": "mask", **m, "id": i}
    m = dict(m)
    (cx, cy, rx, ry), feather, outside = m.pop("oval"), m.pop("feather", 85), m.pop("outside", False)
    shape = {"kind": "radial", "angle": 0.0, "center": {"x": cx, "y": cy}, "rx": rx, "ry": ry, "feather": feather, "invert": False}
    return {"id": i, "name": m.pop("name", "outside" if outside else "subject"), "adjust": {"amount": 100.0, **m}, "invert": outside,
            "visible": True, "on_photo": True, "components": [{"op": "add", "invert": False, "shape": shape}]}


def weaken(d, k, keep=NOT_AMOUNTS):
    return {n: weaken(v, k, keep) if isinstance(v, dict) else v * k if type(v) in (int, float) and n not in keep else v for n, v in d.items()}


def settings(p, as_shot):
    names = sorted(f.stem for f in LOOKS.glob("*.json"))
    if "look" not in p or p["look"] not in [None, *names]:
        sys.exit(f"choose a look for {p.get('name', 'this photo')}: {', '.join(names)}, or null")
    s = json.loads((LOOKS / f"{p['look']}.json").read_text()) if p["look"] else {}
    merge(s, copy.deepcopy({k: v for k, v in p.items() if k not in OURS}))
    if "wb" in p:
        s["wb"] = {"mode": "custom", "scale": "kelvin", "temp": as_shot[0] + p["wb"][0], "tint": as_shot[1] + p["wb"][1]}
    x0, y0, x1, y1 = p.get("crop", [0, 0, 1, 1])
    assert 0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1, f"crop is outside the frame: {p['crop']}"
    s["crop"] = {"flip_v": p.get("flip_v", False), "geometry": {"angle": p.get("angle", 0.0), "rect": {"x0": x0, "y0": y0, "x1": x1, "y1": y1}}}
    s["masks"] = [mask(i + 1, m) for i, m in enumerate(p.get("masks", []))]
    if (k := p.get("strength", 1)) != 1:
        for part in STYLE:
            if part in s:
                s[part] = weaken(s[part], k, NOT_AMOUNTS | {"hue"} if part == "grading" else NOT_AMOUNTS)
        if "contrast" in s.get("light", {}):
            s["light"]["contrast"] *= k
        for m in s["masks"]:
            m["adjust"] = weaken(m["adjust"], k, {"amount"})
    return s


def cli(*args):
    if not Path(CLI).is_file():
        sys.exit("LightCraft not found. Install it (winget install -e --id ArtCraft.LightCraft) or put lightcraft-cli on your PATH.")
    r = subprocess.run([CLI, *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit(f"LightCraft failed: {r.stderr.strip() or r.stdout.strip()[-600:]}")
    return r.stdout


def inspect(raw):
    photo, level = [json.loads(line)["result"] for line in cli("run", "--import", raw, "photo.inspect", "crop.autoStraighten").splitlines()[-2:]]
    return photo["as_shot_wb"] or [6500, 0], (photo.get("meta") or {}).get("iso") or 0, level.get("angle", 0)  # a JPG has no white balance: 6500/0 is neutral


def stored_jpeg(data):
    im, at = None, data.find(b"\xff\xd8\xff")
    while at >= 0:
        try:
            found = Image.open(io.BytesIO(data[at:]))
            if im is None or found.width > im.width:
                found.load()
                im = found
        except OSError:
            pass
        at = data.find(b"\xff\xd8\xff", at + 3)
    return im


def camera_picture(raw, p):
    """The camera's own version of the photo (for a RAW, the biggest JPEG stored inside it), cropped like the edit. None if there is none."""
    im = None
    if raw.suffix.lower() in PICTURES:
        im = ImageOps.exif_transpose(Image.open(raw))
    else:
        with open(raw, "rb") as f:
            data = f.read(8_000_000)  # Sony keeps it near the start; others may keep it further on
            im = stored_jpeg(data)
            if im is None:
                data += f.read()
                im = stored_jpeg(data)
        if im:
            tags = Image.Exif()
            try:
                tags.load(data)  # the RAW's own tags; the stored JPEG often does not say which way up it is
            except SyntaxError:  # Canon CR3, Fuji and others: tags not readable here, so use the stored JPEG's
                tags = im.getexif()
            turn = {3: Image.Transpose.ROTATE_180, 6: Image.Transpose.ROTATE_270, 8: Image.Transpose.ROTATE_90}.get(tags.get(274))
            im = im.transpose(turn) if turn is not None else im
    if im is None:
        return None
    im = ImageOps.flip(im) if p.get("flip_v") else im
    x0, y0, x1, y1 = p.get("crop", [0, 0, 1, 1])
    return im.convert("RGB").crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))


def lost(im):
    """Percent of the picture that is pure black and pure white, where no detail is left."""
    im = im.copy()
    im.thumbnail((1200, 1200))
    r, g, b = im.split()
    n = im.width * im.height / 100
    return sum(ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()[:3]) / n, sum(ImageChops.darker(ImageChops.darker(r, g), b).histogram()[254:]) / n


MEASURES = ("darkest", "middle", "brightest", "colour", "warm darks", "warm lights")


def measure(im):
    """Six numbers for the light and colour of a picture, 0 to 100 (warm: red minus blue, so below 0 is cool)."""
    im = im.copy()
    im.thumbnail((400, 400))
    grey, (r, g, b) = im.convert("L"), im.split()
    levels = sorted(grey.tobytes())
    at = lambda part: levels[int(part * (len(levels) - 1))]
    strongest, weakest = ImageChops.lighter(ImageChops.lighter(r, g), b), ImageChops.darker(ImageChops.darker(r, g), b)
    third, two_thirds = at(1 / 3), at(2 / 3)
    warm = lambda where: ImageStat.Stat(r, where).mean[0] - ImageStat.Stat(b, where).mean[0]
    numbers = (at(.02), at(.5), at(.98), ImageStat.Stat(ImageChops.subtract(strongest, weakest)).mean[0],
               warm(grey.point(lambda v: 255 * (v <= third))), warm(grey.point(lambda v: 255 * (v >= two_thirds))))
    return [round(n / 2.55) for n in numbers]


def against(untouched, new, refs):
    """Lines that show where the edit stands next to the references; several references give a range."""
    before, now, wanted = measure(untouched), measure(new), list(zip(*map(measure, refs)))
    lines = []
    for what, b, n, w in zip(MEASURES, before, now, wanted):
        low, high = min(w), max(w)
        off = f"  REF {low - n} below" if n < low - 5 else f"  REF {n - high} above" if n > high + 5 else ""
        lines.append(f"  {what:<12} before {b:>3}  now {n:>3}  reference {low if low == high else f'{low} to {high}'}{off}")
    return lines


def reference(f):
    try:
        im = camera_picture(Path(f), {})
    except OSError:
        im = None
    if im is None:
        sys.exit(f"cannot use the reference photo {f}: it is missing, or a type this script cannot read (save it as JPG or PNG)")
    return im  # shortcut: colour profiles are ignored, so a wide-colour phone photo measures a little too dull; convert with ImageCms if that matters


def report(name, p, s, iso, tilt, untouched, lost_settings, new):
    black, white = lost(new)
    noise = s.get("detail", {}).get("nr_luminance", 0)
    print(f"{name}: pure black {black:.1f}%, pure white {white:.1f}%, ISO {iso:.0f}, noise reduction {noise}{' plus whatever the preset has' if p.get('preset') else ''}")
    if lost_settings:
        print(f"  CHECK preset: LightCraft could not carry over {', '.join(map(str, lost_settings))}, so this is not exactly the original look.")
    # against an untouched render, not the camera's picture: LightCraft draws near-blacks darker than the camera even with no edit
    ub, uw = lost(untouched)
    if black > ub + 3:
        print(f"  CHECK blacks: only {ub:.1f}% before the edit. Ease contrast, blacks or the dark end of the curve, or say why this photo wants it.")
    if white > uw + .5:
        print(f"  CHECK whites: only {uw:.1f}% before the edit. Lower exposure, whites or the bright end of the curve.")
    was, now = measure(untouched)[1], measure(new)[1]
    if was - now >= 5:
        print(f"  CHECK middle: darker than before the edit ({was} to {now}). Look at faces; raise exposure or the middle of the curve, or say why this photo wants it.")
    if iso >= 1000 and noise < 30:
        print("  CHECK noise: look at a dark, smooth area at 100% (_zoom.jpg, without size). If it is speckled, try nr_luminance 40 to 50.")
    if "angle" not in p and abs(tilt) >= 1:
        print(f'  CHECK level: may lean. Try "angle": {tilt:.1f} and look; the guess is often wrong, so set "angle": 0 if the photo is fine as it is.')


def source(pid, p, raw_dir):
    raw = Path(raw_dir or ".") / p.get("raw", pid)
    if "raw" not in p:
        same = [f for f in raw.parent.glob("*") if f.stem.lower() == raw.name.lower() and f.suffix.lower() in PHOTOS]
        raw = min(same, key=lambda f: PHOTOS.index(f.suffix.lower()), default=raw)
    if not raw.is_file():
        sys.exit(f"photo not found: {raw} (is the card in?)")
    return raw


def render(raw, s, j, new, size=None):
    j.write_text(json.dumps(s, indent=1))
    cli("render", raw, "-o", new, "--settings", j, *(["--size", size] if size else []), "--quality", 95, "--opt", "sharpen=screen", "--opt", "colorSpace=srgb")


def render_preset(raw, s, j, new, p):
    """Render with the user's own preset or LUT file under the recipe, in a throwaway library so their LightCraft stays as it is. Returns the settings that did not carry over."""
    j.write_text(json.dumps(s, indent=1))
    f = Path(p["preset"]).resolve()
    lut = f.suffix.lower() == ".cube"
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as lib:
        got = json.loads(cli("run", "--library", lib, "profile.import" if lut else "preset.import", json.dumps({"paths": [str(f)]})).splitlines()[-1])["result"]["imported"]
        if len(got) != 1:
            sys.exit(f"{f.name} must hold exactly one preset or LUT, found {len(got)}" + (": " + ", ".join(g["name"] for g in got[:20]) + ". Export or unzip the one you want." if got else "."))
        amount = p.get("preset_amount", 100) * p.get("strength", 1)
        steps = [("develop.profile" if lut else "preset.apply", {"id": got[0]["id"], "amount": amount}), ("develop.merge", {"settings": s}),
                 ("app.export", {"path": str(new.resolve()), "quality": 95, "sharpen": "screen", "colorSpace": "srgb", **({"longEdge": p["size"]} if p.get("size") else {})})]
        script = Path(lib) / "steps.jsonl"
        script.write_text("\n".join(json.dumps({"command": c, "params": a}) for c, a in steps), encoding="utf-8")
        cli("run", "--library", lib, "--import", raw, "--script", script)
    if not new.is_file():
        sys.exit(f"LightCraft made no picture with {f.name}")
    return got[0].get("unmapped") or []


def develop(pid, p, raw_dir, out, tmp):
    raw, name = source(pid, p, raw_dir), p.get("name", pid)
    as_shot, iso, tilt = inspect(raw)
    s = settings(p, as_shot)
    j, new = tmp / f"{name}-new.json", tmp / f"{name}.jpg"
    lost_settings = render_preset(raw, s, j, new, p) if p.get("preset") else render(raw, s, j, new, p.get("size"))
    untouched = tmp / f"{name}-untouched.jpg"
    render(raw, {"crop": s["crop"]}, tmp / f"{name}-untouched.json", untouched, 1200)
    final, kept, prev = out / f"{name}.jpg", tmp / f"{name}.json", None
    if final.exists():
        (out / "_previous").mkdir(exist_ok=True)
        n = 1
        while (prev := out / "_previous" / f"{name}-v{n}.jpg").exists():
            n += 1
        shutil.move(final, prev)
        if kept.exists():
            shutil.move(kept, prev.with_suffix(".json"))
    shutil.move(new, final)
    j.replace(kept)
    return final, prev, camera_picture(raw, p), (name, p, s, iso, tilt, rgb(untouched), lost_settings)


def pullback(pid, p, raw_dir, out, tmp):
    raw, name = source(pid, p, raw_dir), p.get("name", pid)
    now, weaker = out / f"{name}.jpg", tmp / f"{name}-weaker.jpg"
    if not now.is_file():
        sys.exit(f"{now} does not exist yet; develop it first")
    p = {**p, "strength": p.get("strength", 1) * .85, "size": 1600}
    s, j = settings(p, inspect(raw)[0]), tmp / f"{name}-weaker.json"
    render_preset(raw, s, j, weaker, p) if p.get("preset") else render(raw, s, j, weaker, 1600)
    return now, weaker


def chart():
    """Every colour of the LUT as an 8 px square, darkest first, so that highlights and shadows (which look at the surroundings) see similar neighbours."""
    n = range(LUT_SIZE)
    colours = [tuple(round(v * 255 / (LUT_SIZE - 1)) for v in (r, g, b)) for b in n for g in n for r in n]  # .cube order: red changes fastest
    order = sorted(range(len(colours)), key=lambda i: (sum(w * v for w, v in zip((299, 587, 114), colours[i])), i))
    side = math.ceil(len(order) ** .5)
    im = Image.new("RGB", (side, side), "white")
    im.putdata([colours[i] for i in order])
    return im.resize((side * 8, side * 8), Image.Resampling.NEAREST), order


def cube(im, order, title):
    side = im.width // 8
    seen = zip(*[iter(im.convert("RGB").resize((side, side), Image.Resampling.NEAREST).tobytes())] * 3)  # shortcut: 8-bit steps, read a 16-bit file if a LUT shows bands in smooth skies
    lines = [None] * len(order)
    for i, c in zip(order, seen):
        lines[i] = " ".join(f"{v / 255:.6f}" for v in c)
    return "\n".join([f'TITLE "{title}"', f"LUT_3D_SIZE {LUT_SIZE}", *lines]) + "\n"


def for_lut(p):
    """The part of a recipe that a LUT can hold, and the names of what is left out."""
    s = settings({k: v for k, v in p.items() if k != "wb"}, None)
    out = [k for k in ("wb", "crop", "angle", "masks") if p.get(k)] + [k for k in s if k not in (*IN_LUT, "crop", "masks")]
    keep = {k: s[k] for k in IN_LUT if k in s}
    if "light" in keep and keep["light"].pop("exposure", 0):
        out.append("exposure")
    return keep, out


def make_lut(recipes, out, pid):
    r, out = json.loads(Path(recipes).read_text(encoding="utf-8")), Path(out)
    p = r["photos"][pid]
    check_names(pid, p)
    if p.get("preset"):
        sys.exit("this recipe uses a preset or LUT file; a LUT made from it would copy somebody's product")
    if out.suffix.lower() != ".cube" or out.exists():
        sys.exit(f"give a new file name ending in .cube, not {out}")
    keep, left = for_lut(p)
    im, order = chart()
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        im.save(d / "chart.png")
        (d / "s.json").write_text(json.dumps(keep), encoding="utf-8")
        cli("render", d / "chart.png", "-o", d / "done.png", "--settings", d / "s.json", "--opt", "sharpen=none", "--opt", "colorSpace=srgb")
        done = rgb(d / "done.png")
    if done.size != im.size:
        sys.exit(f"LightCraft changed the chart's size to {done.size}; no LUT made")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(cube(done, order, out.stem), encoding="utf-8")
    print(out, f"\nnot in the LUT: {', '.join(left) or 'nothing'}")


def sheet(images, cols, cell, path):
    w, h = cell
    g = Image.new("RGB", (cols * (w + 12) - 12, -(-len(images) // cols) * (h + 12) - 12), "white")
    for i, im in enumerate(images):
        if im is None:
            continue
        im = ImageOps.contain(im, cell)
        g.paste(im, ((i % cols) * (w + 12) + (w - im.width) // 2, (i // cols) * (h + 12) + (h - im.height) // 2))
    g.save(path, quality=92)


def rgb(f):
    return Image.open(f).convert("RGB")


def dark_smooth(im, side):
    """Top left corner of the dark square with the least detail, where noise is easiest to see. Pure black is skipped: it hides noise."""
    tiles = []
    for y in range(0, im.height - side + 1, side // 2):
        for x in range(0, im.width - side + 1, side // 2):
            t = ImageStat.Stat(im.crop((x, y, x + side, y + side)).convert("L").resize((30, 30), Image.Resampling.BOX))  # shrunk, so noise does not count as detail
            tiles.append((not 8 <= t.mean[0] <= 70, t.stddev[0] if 8 <= t.mean[0] <= 70 else abs(t.mean[0] - 40), x, y))
    return min(tiles)[2:]


def closeups(im, p):
    """Unshrunk squares of a finished photo: the dark smooth one, then one round each "zoom" point (angle and flip are not followed)."""
    side = min(600, *im.size)
    x0, y0, x1, y1 = p.get("crop", [0, 0, 1, 1])
    corners = [dark_smooth(im, side)]
    for x, y in p.get("zoom", []):
        cx, cy = (x - x0) / (x1 - x0) * im.width, (y - y0) / (y1 - y0) * im.height
        corners.append((int(min(max(cx - side / 2, 0), im.width - side)), int(min(max(cy - side / 2, 0), im.height - side))))
    return [im.crop((x, y, x + side, y + side)) for x, y in corners]


def main(recipes, out, ids, weaker=False):
    r, out = json.loads(Path(recipes).read_text(encoding="utf-8")), Path(out).resolve()
    ids = ids or list(r["photos"])
    for i in ids:
        check_names(i, r["photos"][i])  # before any render, so a typo never passes as a finished edit
        src = Path(r["photos"][i].get("raw", r.get("raw_dir", "."))).resolve()
        if out == src or src in out.parents or out == src.parent:
            sys.exit(f"OUTDIR is inside the RAW folder ({src}); pick another place")
        if (f := r["photos"][i].get("preset")) and not Path(f).is_file():
            sys.exit(f"preset file not found: {f}")
    refs = {} if weaker else {i: [reference(f) for f in r["photos"][i].get("refs", r.get("refs", []))] for i in ids}  # before rendering, so a wrong path fails at once
    tmp = out / "_settings"
    tmp.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(3) as ex:
        done = list(ex.map(lambda i: (pullback if weaker else develop)(i, r["photos"][i], r.get("raw_dir", "."), out, tmp), ids))
    if weaker:
        sheet([rgb(f) for pair in done for f in pair], 2, (900, 900), out / "_pullback.jpg")
        return print(out / "_pullback.jpg", "(now | 15% weaker)")
    blind, answers = [], []
    for i, (f, _, cam, facts) in zip(ids, done):
        print(f, Image.open(f).size)
        report(*facts, rgb(f))
        if refs[i]:
            print(*against(facts[5], rgb(f), refs[i]), sep="\n")
        if cam:
            first = random.random() < .5
            blind += [cam, rgb(f)] if first else [rgb(f), cam]
            answers.append(f"{facts[0]}: the edit is on the {'right' if first else 'left'}")
    sheet([rgb(f) for f in sorted(out.glob("[!_]*.jpg"))], 3, (560, 560), out / "_grid.jpg")
    before = any(old for _, old, _, _ in done)
    sheet([im for new, old, cam, _ in done for im in ([cam, rgb(old) if old else None, rgb(new)] if before else [cam, rgb(new)])], 3 if before else 2, (700, 700), out / "_compare.jpg")
    if most := max(map(len, refs.values())):
        sheet([im for i, (f, *_) in zip(ids, done) if refs[i] for im in [rgb(f), *refs[i], *[None] * (most - len(refs[i]))]], most + 1, (700, 700), out / "_reference.jpg")
    rows = [closeups(rgb(f), r["photos"][i]) for i, (f, *_) in zip(ids, done)]
    cols = max(map(len, rows))
    sheet([im for row in rows for im in [*row, *[None] * (cols - len(row))]], cols, (600, 600), out / "_zoom.jpg")
    if any(r["photos"][i].get("size") for i in ids):
        print('CHECK zoom: "size" is set, so noise cannot be judged in _zoom.jpg; remove it and render again.')
    if blind:
        sheet(blind, 2, (900, 900), out / "_blind.jpg")
        (tmp / "_blind_answers.txt").write_text("\n".join(answers), encoding="utf-8")
    # brighter and over-coloured on purpose: halos, blobs and mask edges show up here first
    sheet([ImageEnhance.Color(ImageOps.contain(rgb(f), (900, 900)).point(lambda v: int(255 * (v / 255) ** .45))).enhance(1.8) for f, *_ in done],
          min(2, len(done)), (900, 900), out / "_maskcheck.jpg")


def selftest():
    p = {"look": "film", "wb": [100, -10], "crop": [0, .1, .5, .9], "color": {"vibrance": 20}, "masks": [{"oval": [.5, .5, .1, .2], "exposure": .4}, {"oval": [.5, .5, .3, .3], "outside": True, "saturation": -20}]}
    s = settings(p, [5000, 10])
    assert (s["wb"]["temp"], s["wb"]["tint"]) == (5100, 0)
    assert s["color"] == {"vibrance": 20, "saturation": -6}, "recipe must add to the look, not replace it"
    assert [m["invert"] for m in s["masks"]] == [False, True] and s["masks"][0]["adjust"] == {"amount": 100.0, "exposure": .4}
    half = settings({**p, "strength": .5}, [5000, 10])
    assert half["color"]["vibrance"] == 10 and half["masks"][0]["adjust"] == {"amount": 100.0, "exposure": .2}
    assert half["grading"]["shadows"] == {"hue": 188, "sat": 8, "lum": 0} and half["wb"] == s["wb"] and half["curve"] == s["curve"], "strength must not shift hues, light or white balance"
    dark = Image.new("RGB", (100, 100), (1, 1, 1))
    dark.paste((255, 255, 255), (0, 0, 25, 100))
    assert lost(dark) == (75, 25)
    for shade, warns in ((100, True), (128, False)):
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            report("x", {"angle": 0}, {}, 100, 0, Image.new("RGB", (90, 90), (128, 128, 128)), [], Image.new("RGB", (90, 90), (shade, shade, shade)))
        assert ("CHECK middle" in said.getvalue()) == warns, "a darkened picture must warn, an unchanged one must not"
    warm, cool = Image.new("RGB", (90, 90), (200, 150, 100)), Image.new("RGB", (90, 90), (40, 60, 90))
    assert measure(warm)[3:] == [39, 39, 39] and measure(cool)[4] == -20
    assert not any("REF" in line for line in against(cool, warm, [warm])), "a photo must match itself"
    assert "REF 40 below" in against(warm, cool, [warm])[1] and "REF" not in against(cool, warm, [cool, warm])[1]
    assert not {"refs", "preset", "preset_amount"} & set(settings({"look": None, "refs": ["x.jpg"], "preset": "x.cube", "preset_amount": 60}, None))
    with tempfile.TemporaryDirectory() as d:
        d, jpg = Path(d), io.BytesIO()
        for n in ("a.JPG", "a.NEF", "a.xmp", "b.jpg", "a.b.CR3"):
            (d / n).touch()
        assert [source(i, {}, d).name for i in ("a", "b", "a.b")] == ["a.NEF", "b.jpg", "a.b.CR3"], "any camera's file must be found, RAW before JPG"
        cool.save(jpg, "JPEG")
        (d / "c.RAF").write_bytes(b"FUJIFILM" + bytes(8_000_000) + jpg.getvalue())
        assert camera_picture(d / "c.RAF", {}).size == (90, 90), "a camera picture stored late in the file must be found"
    im, order = chart()
    rows = [tuple(map(float, line.split())) for line in cube(im, order, "x").splitlines()[2:]]
    assert len(rows) == 33 ** 3 and rows[0] == (0, 0, 0) and rows[32] == (1, 0, 0) and rows[33 * 33 - 1] == (1, 1, 0) and rows[-1] == (1, 1, 1), "an unedited chart must give a LUT that changes nothing"
    keep, left = for_lut({**p, "light": {"exposure": 1}, "grain": {"amount": 9}})
    assert "exposure" not in keep["light"] and not {"wb", "crop", "masks", "effects", "grain"} & set(keep) and {"wb", "crop", "masks", "effects", "grain", "exposure"} <= set(left)
    assert "oval" in p["masks"][0] and "mixer" not in settings({"look": None}, None)
    for recipe in [p, *({k: v for k, v in json.loads(f.read_text()).items() if k not in OURS} for f in LOOKS.glob("*.json"))]:
        check_names("x", recipe)
    for typo in ({"light": {"exposur": 1}}, {"masks": [{"oval": [.5, .5, .1, .1], "exposur": 1}]}):
        try:
            check_names("x", typo)
            raise AssertionError("a misspelled setting name was accepted")
        except SystemExit:
            pass
    big = Image.new("RGB", (1800, 1200), (200, 200, 200))
    big.paste((30, 30, 30), (1200, 600, 1800, 1200))
    assert dark_smooth(big, 600) == (1200, 600), "the close-up must find the dark smooth area"
    got = closeups(big, {"crop": [0.5, 0, 1, 1], "zoom": [[1, 1], [0, 0]]})
    assert [c.getpixel((300, 300)) for c in got] == [(30, 30, 30), (30, 30, 30), (200, 200, 200)] and all(c.size == (600, 600) for c in got)
    try:
        settings({"name": "x"}, None)
        raise AssertionError("a recipe without a look was accepted")
    except SystemExit:
        pass
    try:
        settings({"look": None, "crop": [0, 0, 1.2, 1]}, None)
    except AssertionError:
        print("selftest ok")
    else:
        sys.exit("a crop outside the frame was accepted")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif sys.argv[1:2] == ["--lut"]:
        make_lut(*sys.argv[2:]) if len(sys.argv) == 5 else sys.exit(__doc__)
    else:
        args = [a for a in sys.argv[1:] if a != "--pullback"]
        if len(args) < 2:
            sys.exit(__doc__)
        main(args[0], args[1], args[2:], "--pullback" in sys.argv)
