"""Photo edition of the renderer: real-photo backgrounds for every scene.
   python render3.py SPEC.py BUILD_DIR PHOTO_DIR [idx...]
SPEC must define PH = {scene_index: photo_key}. Scenes of type big/note (and any in HERO) show the photo
sharply with a slow push-in; other scenes sit on a blurred, darkened copy of the last photo."""
import sys, os, json, importlib.util, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(__file__))
import render2 as R2
R = R2.R; W, H, FPS, C = R.W, R.H, R.FPS, R.C
HERO_TYPES = ("big", "note")
_cache = {}
def load(pdir, key):
    if key not in _cache:
        im = Image.open(f"{pdir}/{key}.png").convert("RGB")
        s = max((W * 1.12) / im.width, (H * 1.12) / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        _cache[key] = im
    return _cache[key]

def shade(im, k):
    # darken + vignette towards the centre-left where text sits
    dark = Image.new("RGB", im.size, (5, 10, 20))
    return Image.blend(im, dark, k)

def hero_bg(pdir, key, t, dur):
    im = load(pdir, key); z = 1.0 + 0.10 * (t / max(dur, 0.1))        # slow push-in
    cw = min(im.width, im.height * W / H) / z; ch = cw * H / W
    x0 = (im.width - cw) / 2; y0 = (im.height - ch) / 2
    fr = im.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR)
    return shade(fr, 0.55)

_blur = {}
def soft_bg(pdir, key):
    if key not in _blur:
        im = load(pdir, key); x0 = (im.width - W) // 2; y0 = (im.height - H) // 2
        fr = im.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(14))
        _blur[key] = shade(ImageEnhance.Color(fr).enhance(0.75), 0.62)
    return _blur[key].copy()

def draw_scene(d, spec, sc, t, dur):
    if sc["v"] == "stack": R2.s_stack(d, spec, t, dur, sc)
    elif sc["v"] == "table": R.s_table(d, t, dur, sc, spec.ROWS)
    else: R.FUN[sc["v"]](d, t, dur, sc)

def render_scene(spec, pdir, i, key, dur, out, t_off, t_total):
    sc = spec.SCENES[i]; n = int(round(dur * FPS))
    hero = sc["v"] in HERO_TYPES or i in getattr(spec, "HERO", ())
    cont = sc["v"] in R2.CONT or sc["v"] in ("drain", "jar") or sc.get("mode") == "sweep"
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    last = None
    for f in range(n):
        t = f / FPS
        if hero:
            base = hero_bg(pdir, key, t, dur); d = ImageDraw.Draw(base)
            draw_scene(d, spec, sc, min(t, 3.5), dur)
        else:
            static = not cont and t >= 3.5
            if static and last is not None: base = last
            else:
                base = soft_bg(pdir, key); d = ImageDraw.Draw(base); draw_scene(d, spec, sc, t, dur)
                last = base if static or t + 1 / FPS >= 3.5 else None
        im = base.copy(); d = ImageDraw.Draw(im)
        d.rectangle([0, H - 8, int(W * (t_off + t) / t_total), H], fill=C["gold"])
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()

def keys_for(spec):
    ks, cur = [], None
    for i in range(len(spec.SCENES)):
        cur = spec.PH.get(i, cur) or next(iter(spec.PH.values())); ks.append(cur)
    return ks

if __name__ == "__main__":
    spec_path, build, pdir = sys.argv[1:4]
    s = importlib.util.spec_from_file_location("s", spec_path); spec = importlib.util.module_from_spec(s); s.loader.exec_module(spec)
    durs = json.load(open(f"{build}/audio/durs.json")); ks = keys_for(spec)
    idx = [int(x) for x in sys.argv[4:]] or range(len(durs))
    os.makedirs(f"{build}/video", exist_ok=True); total = sum(durs)
    for i in idx:
        render_scene(spec, pdir, i, ks[i], durs[i], f"{build}/video/s{i:02d}.mp4", sum(durs[:i]), total)
        print("done", i, flush=True)
