"""Motion-graphics renderer for the finance channel. Usage:
   python render.py SPEC.py BUILD_DIR [scene_index ...]
Writes BUILD_DIR/video/sNN.mp4 (video only) for each scene, using BUILD_DIR/audio/durs.json."""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
FD = "/usr/share/fonts/opentype/inter/"
C = dict(bg=(11, 27, 51), bg2=(16, 38, 70), panel=(22, 48, 86), line=(44, 72, 112),
         white=(245, 247, 250), muted=(143, 163, 191), green=(46, 204, 113), red=(231, 76, 60),
         gold=(245, 184, 65), orange=(240, 140, 50), blue=(80, 160, 255))
_fc = {}
def F(w, s):
    k = (w, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + f"Inter-{w}.otf", s)
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def lerp(a, b, x): return a + (b - a) * x
def lc(c1, c2, x): return tuple(int(lerp(a, b, clamp(x))) for a, b in zip(c1, c2))
def col(name): return C.get(name, C["white"])
def money(v): return f"${int(round(v)):,}"

_BG = None
def background():
    global _BG
    if _BG is None:
        im = Image.new("RGB", (W, H), C["bg"]); d = ImageDraw.Draw(im)
        for y in range(H):
            d.line([(0, y), (W, y)], fill=lc(C["bg2"], C["bg"], y / H))
        _BG = im
    return _BG.copy()

def text_c(d, xy, s, font, fill, anchor="mm"): d.text(xy, s, font=font, fill=fill, anchor=anchor)

def fit_font(d, s, w, maxw, start):
    size = start
    while size > 30 and d.textlength(s, font=F(w, size)) > maxw: size -= 4
    return F(w, size)

def appear(t, delay=0.0, dur=0.45): return ease((t - delay) / dur)

# ---------------------------------------------------------------- scenes
def s_big(d, t, dur, sc):
    lines, color = sc["lines"], col(sc.get("color", "white"))
    fonts = [fit_font(d, l, "Black", 1700, 150) for l in lines]
    hs = [f.size * 1.15 for f in fonts]; sub = sc.get("sub", "")
    total = sum(hs) + (90 if sub else 0); y = H / 2 - total / 2
    for i, (l, f, h) in enumerate(zip(lines, fonts, hs)):
        a = appear(t, 0.15 * i)
        text_c(d, (W / 2, y + h / 2 + (1 - a) * 50), l, f, lc(C["bg"], color, a)); y += h
    if sub:
        a = appear(t, 0.15 * len(lines) + 0.1)
        text_c(d, (W / 2, y + 50), sub, fit_font(d, sub, "Medium", 1600, 58), lc(C["bg"], C["muted"], a))

def s_note(d, t, dur, sc):
    lines = sc["text"].split("\n"); sub = sc.get("sub", "")
    f = F("Bold", 92); lh = 118
    total = len(lines) * lh + (100 if sub else 0); y0 = H / 2 - total / 2
    a = appear(t, 0, 0.5)
    d.rectangle([180, y0 - 10, 180 + 14, y0 - 10 + int((total + 10) * a)], fill=C["gold"])
    for i, l in enumerate(lines):
        b = appear(t, 0.1 + 0.15 * i)
        d.text((240 + (1 - b) * 40, y0 + i * lh), l, font=fit_font(d, l, "Bold", 1500, 92), fill=lc(C["bg"], C["white"], b))
    if sub:
        b = appear(t, 0.2 + 0.15 * len(lines))
        d.text((240, y0 + len(lines) * lh + 20), sub, font=F("Medium", 54), fill=lc(C["bg"], C["muted"], b))

def s_drain(d, t, dur, sc):
    x = clamp((t - 0.6) / max(1, dur - 1.6))
    v = 2000 * (1 - ease(x)); day = 1 + int(11 * x)
    text_c(d, (W / 2, 230), "TAKE-HOME PAY", F("SemiBold", 48), C["muted"])
    text_c(d, (W / 2, 450), money(v), F("Black", 260), lc(C["white"], C["red"], x))
    bx, by, bw, bh = 360, 650, 1200, 46
    d.rounded_rectangle([bx, by, bx + bw, by + bh], 23, fill=C["panel"])
    d.rounded_rectangle([bx, by, bx + max(46, int(bw * (1 - ease(x)))), by + bh], 23, fill=lc(C["green"], C["red"], x))
    text_c(d, (W / 2, 820), f"DAY {day}", F("ExtraBold", 96), C["gold"] if day < 12 else C["red"])

TITLE = "$2,000 / month  ·  take-home"
def s_table(d, t, dur, sc, rows):
    n, new, mode = sc.get("n", 0), sc.get("new", -1), sc.get("mode", "")
    text_c(d, (W / 2, 95), TITLE, F("ExtraBold", 64), C["white"])
    x0, x1, y0, rh = 170, 1750, 170, 96
    sweep = int(clamp(t / max(0.1, dur - 0.8)) * 8) if mode == "sweep" else -1
    for i in range(8):
        y = y0 + i * rh
        if i < n:
            lab, amt, src, note, cname = rows[i]
            a = appear(t, 0.0, 0.6) if i == new else 1.0
            off = (1 - a) * 300
            hl = (i == new and t < 2.5) or i == sweep
            d.rounded_rectangle([x0 + off, y + 6, x1 + off, y + rh - 6], 18,
                                fill=C["panel"], outline=C["gold"] if hl else C["line"], width=4 if hl else 2)
            tc = lc(C["panel"], C["white"], a)
            d.ellipse([x0 + 26 + off, y + 26, x0 + 70 + off, y + 70], fill=lc(C["panel"], col(cname) if cname != "white" else C["blue"], a))
            text_c(d, (x0 + 48 + off, y + 48), str(i + 1), F("Bold", 28), lc(C["panel"], C["bg"], a))
            d.text((x0 + 100 + off, y + 48), lab, font=F("SemiBold", 44), fill=tc, anchor="lm")
            d.text((x0 + 640 + off, y + 48), src, font=F("Medium", 34), fill=lc(C["panel"], C["muted"], a), anchor="lm")
            if note: d.text((x0 + 1050 + off, y + 48), note, font=F("Medium", 30), fill=lc(C["panel"], C["muted"], a), anchor="lm")
            d.text((x1 - 30 + off, y + 48), amt, font=F("ExtraBold", 50), fill=lc(C["panel"], col(cname), a), anchor="rm")
        else:
            d.rounded_rectangle([x0, y + 6, x1, y + rh - 6], 18, outline=C["line"], width=2)
            text_c(d, (x0 + 48, y + 48), str(i + 1), F("Bold", 28), C["line"])
    if mode == "total":
        a = appear(t, 0.3)
        y = y0 + 8 * rh + 14
        d.text((x0 + 20, y + 30), "Every dollar has a job", font=F("Bold", 44), fill=lc(C["bg"], C["green"], a), anchor="lm")
        d.text((x1 - 30, y + 30), "= $2,000", font=F("Black", 56), fill=lc(C["bg"], C["white"], a), anchor="rm")

def s_pie(d, t, dur, sc):
    st = sc["stage"]; cx, cy, r = 560, 560, 330
    parts = [("Needs", 50, C["blue"], "$1,000"), ("Wants", 30, C["gold"], "$600"), ("Savings", 20, C["green"], "$400")]
    a = appear(t, 0, 0.9); start = -90
    for name, p, c, m in parts:
        ext = 360 * p / 100 * a
        d.pieslice([cx - r, cy - r, cx + r, cy + r], start, start + ext, fill=c, outline=C["bg"], width=6); start += 360 * p / 100
    for i, (name, p, c, m) in enumerate(parts):
        y = 340 + i * 150; b = appear(t, 0.3 + 0.15 * i)
        d.rounded_rectangle([1060, y, 1100, y + 40], 8, fill=lc(C["bg"], c, b))
        d.text((1130, y + 20), f"{p}%  {name}", font=F("Bold", 58), fill=lc(C["bg"], C["white"], b), anchor="lm")
        if st >= 1:
            e = appear(t, 0.2 + 0.25 * i) if st == 1 else 1
            d.text((1700, y + 20), m, font=F("ExtraBold", 58), fill=lc(C["bg"], c, e), anchor="rm")
    if st == 2:
        e = appear(t, 0.6, 0.6)
        d.rounded_rectangle([1050, 820, 1750, 990], 20, fill=lc(C["bg"], (70, 25, 30), e), outline=lc(C["bg"], C["red"], e), width=4)
        d.text((1090, 865), "Rent  –$900", font=F("ExtraBold", 54), fill=lc(C["bg"], C["red"], e), anchor="lm")
        d.text((1090, 940), "$100 left for food, power, phone, transport", font=F("Medium", 32), fill=lc(C["bg"], C["white"], e), anchor="lm")
    text_c(d, (W / 2, 80), "The 50 / 30 / 20 rule on $2,000", F("ExtraBold", 58), C["white"])

def bar(d, x, y, w, h, segs, label, sub):
    d.rounded_rectangle([x, y, x + w, y + h], 22, fill=C["panel"], outline=C["line"], width=3)
    yy = y + h
    for frac, c, txt in segs:
        hh = int(h * frac)
        if hh > 40:
            d.rounded_rectangle([x + 8, yy - hh + 4, x + w - 8, yy - 4], 16, fill=c)
            if txt and hh > 60: text_c(d, (x + w / 2, yy - hh / 2), txt, F("Bold", 40), C["bg"])
        yy -= hh
    text_c(d, (x + w / 2, y - 70), label, F("ExtraBold", 56), C["white"])
    text_c(d, (x + w / 2, y + h + 50), sub, F("Medium", 40), C["muted"])

def s_paychecks(d, t, dur, sc):
    st = sc["stage"]; a = appear(t, 0.2, 1.2)
    p1 = [(1.0, C["green"], "~$1,000")]; p2 = [(1.0, C["green"], "~$1,000")]
    s1 = s2 = "unassigned"
    if st == 1:
        p1 = [(0.9 * a, C["red"], "Rent $900"), (1 - 0.9 * a, C["green"], "")]; s1 = "$100 left"
    if st == 2:
        p1 = [(0.9, C["red"], "Rent $900"), (0.1, C["green"], "")]; s1 = "$100 left"
        p2 = [(1 - a, C["green"], ""), ]; s2 = "\"free money\" - spent"
    if st == 3:
        p1 = [(0.45 * a, C["blue"], "Rent $450"), (1 - 0.45 * a, C["green"], "other jobs")]
        p2 = [(0.45 * a, C["blue"], "Rent $450"), (1 - 0.45 * a, C["green"], "other jobs")]; s1 = s2 = "balanced"
    bar(d, 420, 220, 380, 640, p1, "Paycheck 1", s1)
    bar(d, 1120, 220, 380, 640, p2, "Paycheck 2", s2)

def s_bills(d, t, dur, sc):
    text_c(d, (W / 2, 110), "WEEK 3", F("Black", 90), C["gold"])
    bills = [("Phone bill", "$80"), ("Car insurance", "$110"), ("Card minimum", "$40")]
    for i, (n, m) in enumerate(bills):
        a = appear(t, 0.25 + 0.45 * i, 0.5); y = 260 + i * 160 - (1 - a) * 200
        if a > 0:
            d.rounded_rectangle([560, y, 1360, y + 130], 20, fill=C["panel"], outline=C["red"], width=3)
            d.text((610, y + 65), n, font=F("Bold", 54), fill=C["white"], anchor="lm")
            d.text((1310, y + 65), m, font=F("ExtraBold", 54), fill=C["red"], anchor="rm")
    b = appear(t, 1.8)
    text_c(d, (W / 2, 830), "Balance: $0", F("Black", 110), lc(C["bg"], C["red"], b))
    text_c(d, (W / 2, 950), "example amounts", F("Medium", 32), lc(C["bg"], C["muted"], b))

def s_jar(d, t, dur, sc):
    x = clamp((t - 0.3) / max(1, dur - 1.5)); m = 1 + int(11 * ease(x))
    text_c(d, (W / 2, 120), "$100 a month, first", F("ExtraBold", 60), C["white"])
    for i in range(12):
        h = 40 * (i + 1) * 0.95 if i < m else 0
        bx = 330 + i * 108
        d.rounded_rectangle([bx, 820 - 40 * 12 * 0.95, bx + 80, 820], 10, outline=C["line"], width=2)
        if h: d.rounded_rectangle([bx, 820 - h, bx + 80, 820], 10, fill=C["green"])
        text_c(d, (bx + 40, 860), str(i + 1), F("Medium", 30), C["muted"])
    text_c(d, (W / 2, 960), f"Month {m}:  {money(100 * m)}", F("Black", 80), C["green"])

def s_checkpoint(d, t, dur, sc):
    text_c(d, (W / 2, 100), "Mid-month check", F("ExtraBold", 62), C["white"])
    x0, y0, cw, ch = 460, 190, 140, 100
    for i in range(30):
        r, c = divmod(i, 7); x = x0 + c * cw; y = y0 + r * ch
        day = i + 1; hl = day == 15
        a = appear(t, 0.4) if hl else 1
        d.rounded_rectangle([x + 6, y + 6, x + cw - 6, y + ch - 6], 12,
                            fill=lc(C["panel"], C["gold"], a) if hl else C["panel"])
        text_c(d, (x + cw / 2, y + ch / 2), str(day), F("Bold", 40), C["bg"] if hl and a > 0.5 else C["muted"])
    b = appear(t, 0.9)
    text_c(d, (W / 2, 900), "Groceries spent:  $___ / $150", F("ExtraBold", 66), lc(C["bg"], C["gold"], b))
    text_c(d, (W / 2, 990), "Over? Week 3-4 gets tighter. Savings doesn't.", F("Medium", 40), lc(C["bg"], C["muted"], b))

def s_irregular(d, t, dur, sc):
    text_c(d, (W / 2, 110), "Not monthly. Always happens.", F("ExtraBold", 66), C["white"])
    items = ["Birthdays", "A new tire", "Doctor's copay", "Yearly subscription"]
    for i, it in enumerate(items):
        a = appear(t, 0.3 + 0.8 * i); r, c = divmod(i, 2)
        x = 300 + c * 680; y = 300 + r * 300 + (1 - a) * 60
        if a > 0:
            d.rounded_rectangle([x, y, x + 620, y + 240], 26, fill=C["panel"], outline=lc(C["bg"], C["gold"], a), width=4)
            text_c(d, (x + 310, y + 120), it, F("Bold", 58), lc(C["bg"], C["white"], a))

def s_formula(d, t, dur, sc):
    steps = [("Every surprise cost from last year", C["white"], "Bold", 70),
             ("add them up", C["muted"], "Medium", 54), ("÷ 12", C["gold"], "Black", 130),
             ("= your monthly number", C["green"], "ExtraBold", 80)]
    y = 230
    for i, (s, c, w, sz) in enumerate(steps):
        a = appear(t, 0.6 * i)
        text_c(d, (W / 2, y + (1 - a) * 40), s, F(w, sz), lc(C["bg"], c, a)); y += sz + 110

def s_split4(d, t, dur, sc):
    a = appear(t, 0.2, 0.4); b = appear(t, 1.2, 0.8)
    text_c(d, (W / 2, 210), "$200 / month", F("Black", 120), lc(C["white"], C["muted"], b))
    if b > 0:
        d.line([(W / 2 - 80, 300), (W / 2 + 80, 300)], fill=lc(C["bg"], C["red"], b), width=10)
    for i in range(4):
        e = appear(t, 1.3 + 0.25 * i); x = 210 + i * 390
        if e > 0:
            d.rounded_rectangle([x, 440 + (1 - e) * 80, x + 330, 760 + (1 - e) * 80], 26, fill=C["panel"], outline=C["gold"], width=4)
            text_c(d, (x + 165, 560 + (1 - e) * 80), "$50", F("Black", 110), C["gold"])
            text_c(d, (x + 165, 690 + (1 - e) * 80), f"Week {i + 1}", F("Medium", 44), C["muted"])
    text_c(d, (W / 2, 900), "Same money. Easier to track.", F("Bold", 60), lc(C["bg"], C["white"], appear(t, 2.6)))

def s_columns(d, t, dur, sc):
    cols = [("$1,800", [("Buffer", "$50"), ("Weekly money", "$35"), ("Groceries", "tighter")], C["red"]),
            ("$2,000", [("Buffer", "$100"), ("Weekly money", "$50"), ("Groceries", "$300")], C["white"]),
            ("$2,400", [("Buffer", "+$200"), ("Smallest debt", "+$200"), ("Everything else", "same")], C["green"])]
    for i, (hd, rows, c) in enumerate(cols):
        a = appear(t, 0.25 * i); x = 160 + i * 550; y = 180 + (1 - a) * 60
        d.rounded_rectangle([x, y, x + 500, y + 700], 26, fill=C["panel"], outline=lc(C["bg"], c, a), width=4)
        text_c(d, (x + 250, y + 90), hd, F("Black", 90), lc(C["bg"], c, a))
        for j, (k, v) in enumerate(rows):
            yy = y + 250 + j * 140
            d.text((x + 40, yy), k, font=F("Medium", 38), fill=lc(C["bg"], C["muted"], a))
            d.text((x + 40, yy + 50), v, font=F("ExtraBold", 52), fill=lc(C["bg"], C["white"], a))

def s_split2(d, t, dur, sc):
    text_c(d, (W / 2, 200), "+$400", F("Black", 150), C["green"])
    items = [("$200", "Buffer", "until 1 month of expenses"), ("$200", "Smallest debt", "until it's gone")]
    for i, (m, n, s) in enumerate(items):
        a = appear(t, 0.6 + 0.5 * i); x = 260 + i * 720
        d.line([(W / 2, 300), (x + 330, 420)], fill=lc(C["bg"], C["line"], a), width=6)
        d.rounded_rectangle([x, 420, x + 660, 820], 26, fill=C["panel"], outline=lc(C["bg"], C["gold"], a), width=4)
        text_c(d, (x + 330, 530), m, F("Black", 110), lc(C["panel"], C["gold"], a))
        text_c(d, (x + 330, 660), n, F("Bold", 60), lc(C["panel"], C["white"], a))
        text_c(d, (x + 330, 750), s, F("Medium", 38), lc(C["panel"], C["muted"], a))
    text_c(d, (W / 2, 950), "Give it a job before it arrives.", F("Bold", 56), lc(C["bg"], C["white"], appear(t, 1.8)))

def s_endcard(d, t, dur, sc):
    a = appear(t)
    text_c(d, (W / 2, 160), "NEXT", F("Black", 70), lc(C["bg"], C["gold"], a))
    d.rounded_rectangle([210, 260, 1110, 770], 30, fill=C["panel"], outline=C["line"], width=4)
    text_c(d, (660, 450), "The 50/30/20 Rule", F("Black", 72), C["white"])
    text_c(d, (660, 550), "Is Broken", F("Black", 72), C["red"])
    text_c(d, (660, 670), "Wednesday", F("Medium", 44), C["muted"])
    d.ellipse([1300, 330, 1700, 730], outline=C["line"], width=4)
    text_c(d, (1500, 530), "SUBSCRIBE", F("ExtraBold", 50), C["white"])

FUN = dict(big=s_big, note=s_note, drain=s_drain, pie=s_pie, paychecks=s_paychecks, bills=s_bills,
           jar=s_jar, checkpoint=s_checkpoint, irregular=s_irregular, formula=s_formula, split4=s_split4,
           columns=s_columns, split2=s_split2, endcard=s_endcard)

def render_scene(spec, i, dur, out, t_off, t_total):
    sc = spec.SCENES[i]; n = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    last_key, last = None, None
    for f in range(n):
        t = f / FPS
        # static after 3.5s for non-continuous scenes: reuse the frame, only the progress bar moves
        cont = sc["v"] in ("drain", "jar") or sc.get("mode") == "sweep"
        key = None if cont or t < 3.5 else "static"
        if key and key == last_key:
            base = last
        else:
            base = background(); d = ImageDraw.Draw(base)
            if sc["v"] == "table": s_table(d, t, dur, sc, spec.ROWS)
            else: FUN[sc["v"]](d, t, dur, sc)
            last, last_key = base, key
        im = base.copy(); d = ImageDraw.Draw(im)
        prog = (t_off + t) / t_total
        d.rectangle([0, H - 8, int(W * prog), H], fill=C["gold"])
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    spec_path, build = sys.argv[1], sys.argv[2]
    s = importlib.util.spec_from_file_location("s", spec_path); spec = importlib.util.module_from_spec(s); s.loader.exec_module(spec)
    durs = json.load(open(f"{build}/audio/durs.json"))
    idx = [int(x) for x in sys.argv[3:]] or range(len(durs))
    os.makedirs(f"{build}/video", exist_ok=True)
    total = sum(durs)
    for i in idx:
        render_scene(spec, i, durs[i], f"{build}/video/s{i:02d}.mp4", sum(durs[:i]), total)
        print("done", i, flush=True)
