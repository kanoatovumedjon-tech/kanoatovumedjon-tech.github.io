"""Video 2 scene types, on top of render.py. Usage: python render2.py SPEC.py BUILD_DIR [idx...]"""
import sys, os, json, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from render import C, F, W, H, text_c, appear, lc, money, clamp, ease, col, fit_font

def s_pie3(d, t, dur, sc):
    st = sc["stage"]; cx, cy, r = 560, 560, 330
    parts = [("Needs", 50, C["blue"]), ("Wants", 30, C["gold"]), ("Savings + debt", 20, C["green"])]
    a = appear(t, 0, 0.9); start = -90
    for name, p, c in parts:
        ext = 360 * p / 100 * a
        cc = c
        if st == 1 and name == "Needs": cc = lc(c, C["red"], appear(t, 1.2, 0.8))
        d.pieslice([cx - r, cy - r, cx + r, cy + r], start, start + ext, fill=cc, outline=C["bg"], width=6)
        start += 360 * p / 100
    for i, (name, p, c) in enumerate(parts):
        y = 330 + i * 150; b = appear(t, 0.3 + 0.15 * i)
        d.rounded_rectangle([1060, y, 1100, y + 40], 8, fill=lc(C["bg"], c, b))
        d.text((1130, y + 20), f"{p}%  {name}", font=F("Bold", 58), fill=lc(C["bg"], C["white"], b), anchor="lm")
    if st == 1:
        e = appear(t, 0.9, 0.6); y = 780 - (1 - e) * 120
        d.rounded_rectangle([1050, y, 1750, y + 170], 20, fill=lc(C["bg"], (70, 25, 30), e), outline=lc(C["bg"], C["red"], e), width=4)
        d.text((1090, y + 55), "Real rent  $1,100", font=F("ExtraBold", 56), fill=lc(C["bg"], C["red"], e), anchor="lm")
        d.text((1090, y + 125), "Needs slice overflows", font=F("Medium", 36), fill=lc(C["bg"], C["white"], e), anchor="lm")
    text_c(d, (W / 2, 80), "The 50 / 30 / 20 rule", F("ExtraBold", 58), C["white"])

def s_cards(d, t, dur, sc):
    text_c(d, (W / 2, 160), sc["title"], F("ExtraBold", 64), C["white"])
    n = len(sc["items"]); cw = 480; gap = 70; x0 = (W - (n * cw + (n - 1) * gap)) / 2
    for i, (hd, sub, c) in enumerate(sc["items"]):
        a = appear(t, 0.25 * i); x = x0 + i * (cw + gap); y = 330 + (1 - a) * 80
        d.rounded_rectangle([x, y, x + cw, y + 420], 30, fill=C["panel"], outline=lc(C["bg"], col(c), a), width=5)
        text_c(d, (x + cw / 2, y + 180), hd, F("Black", 110), lc(C["panel"], col(c), a))
        text_c(d, (x + cw / 2, y + 300), sub, F("Medium", 46), lc(C["panel"], C["muted"], a))

def s_stack(d, spec, t, dur, sc):
    items = spec.NEEDS_B; n = sc["n"]; build = sc.get("build"); over = sc.get("over")
    text_c(d, (W / 2, 80), "$3,000 take-home  ·  real needs", F("ExtraBold", 58), C["white"])
    x, w, base, scale = 640, 640, 990, 0.42  # px per dollar
    limit_y = base - 1500 * scale
    yy = base; total = 0
    for i in range(n):
        lab, amt = items[i]
        a = appear(t, 0.3 + i * (dur - 1.5) / max(1, n), 0.5) if build else 1.0
        if a <= 0: break
        hh = amt * scale * a
        if hh < 10: break
        c = C["blue"] if total + amt <= 1500 else C["red"]
        d.rounded_rectangle([x, yy - hh + 3, x + w, yy - 3], 12, fill=c)
        if hh > 34:
            d.text((x + 24, yy - hh / 2), lab, font=F("Bold", 34 if hh < 60 else 40), fill=C["bg"], anchor="lm")
            d.text((x + w - 24, yy - hh / 2), money(amt), font=F("ExtraBold", 34 if hh < 60 else 40), fill=C["bg"], anchor="rm")
        else:
            d.text((x + w + 30, yy - hh / 2), f"{lab}  {money(amt)}", font=F("Bold", 32), fill=C["muted"], anchor="lm")
        yy -= hh; total += amt * a
    for k in range(0, w, 40):  # dashed limit line
        d.line([(x - 60 + k, limit_y), (x - 60 + k + 22, limit_y)], fill=C["gold"], width=6)
    d.text((x - 90, limit_y), "50% = $1,500", font=F("Bold", 44), fill=C["gold"], anchor="rm")
    text_c(d, (1600, 560), money(total), F("Black", 120), C["red"] if total > 1500 else C["white"])
    text_c(d, (1600, 660), "needs so far", F("Medium", 40), C["muted"])
    if over:
        e = appear(t, 0.3)
        text_c(d, (1600, 820), "+$380 over", F("Black", 90), lc(C["bg"], C["red"], e))
        text_c(d, (1600, 910), "before a single want", F("Medium", 40), lc(C["bg"], C["white"], e))

def s_drainsave(d, t, dur, sc):
    text_c(d, (W / 2, 110), "Where the $380 comes from", F("ExtraBold", 62), C["white"])
    x = clamp((t - 0.8) / max(1, dur - 2.5)); v = 600 - 380 * ease(x)
    bx, by, bw, bh = 760, 260, 400, 600
    d.rounded_rectangle([bx, by, bx + bw, by + bh], 26, fill=C["panel"], outline=C["line"], width=3)
    hh = bh * v / 600
    d.rounded_rectangle([bx + 10, by + bh - hh, bx + bw - 10, by + bh - 10], 20, fill=lc(C["green"], C["red"], x))
    text_c(d, (bx + bw / 2, by - 0 + bh + 60), "The 20%  (savings + debt)", F("Bold", 44), C["muted"])
    text_c(d, (1500, 520), money(v), F("Black", 120), lc(C["green"], C["red"], x))
    text_c(d, (1500, 620), "left of $600", F("Medium", 40), C["muted"])
    text_c(d, (380, 520), "−$380", F("Black", 110), lc(C["bg"], C["red"], appear(t, 0.6)))
    text_c(d, (380, 620), "to cover needs", F("Medium", 40), lc(C["bg"], C["muted"], appear(t, 0.6)))

def box(d, x, y, w, h, title, val, c, a):
    d.rounded_rectangle([x, y, x + w, y + h], 24, fill=C["panel"], outline=lc(C["bg"], c, a), width=4)
    text_c(d, (x + w / 2, y + h * 0.36), title, F("Bold", 42), lc(C["panel"], C["muted"], a))
    if val: text_c(d, (x + w / 2, y + h * 0.68), val, F("Black", 60), lc(C["panel"], c, a))

def arrow(d, p1, p2, a):
    if a <= 0: return
    x1, y1 = p1; x2, y2 = p2; xm = x1 + (x2 - x1) * a; ym = y1 + (y2 - y1) * a
    d.line([(x1, y1), (xm, ym)], fill=C["line"], width=8)

def s_flow(d, t, dur, sc):
    st = sc["stage"]
    text_c(d, (W / 2, 90), "The leftover split", F("ExtraBold", 62), C["white"])
    box(d, 760, 160, 400, 170, "Paycheck", "", C["white"], 1)
    a1 = appear(t, 0.2) if st == 1 else 1
    arrow(d, (960, 330), (560, 420), a1); arrow(d, (960, 330), (1360, 420), a1)
    box(d, 360, 420, 400, 190, "1. Needs", "real cost", C["blue"], a1)
    box(d, 1160, 420, 400, 190, "Leftover", "", C["white"], a1)
    if st >= 2:
        a2 = appear(t, 0.2) if st == 2 else 1
        arrow(d, (1360, 610), (1110, 720), a2); arrow(d, (1360, 610), (1610, 720), a2)
        box(d, 920, 720, 380, 200, "2. Future  50%", "save · debt", C["green"], a2)
        box(d, 1420, 720, 380, 200, "2. Life  50%", "fun · food out", C["gold"], a2)
    if st >= 3:
        a3 = appear(t, 0.2)
        d.rounded_rectangle([820, 950, 1400, 1040], 45, fill=lc(C["bg"], C["green"], a3))
        text_c(d, (1110, 995), "3. Floor: never under $50", F("ExtraBold", 40), lc(C["bg"], C["bg"], a3) if a3 < .5 else C["bg"])

def s_checklist(d, t, dur, sc):
    text_c(d, (W / 2, 100), "The 60-day test", F("ExtraBold", 62), C["gold"])
    items = sc["items"]; start = sc.get("start", 0)
    for i, (lab, ok) in enumerate(items):
        a = appear(t, 0.3 + 0.7 * (i - start)) if i >= start else 1
        if a <= 0: continue
        y = 200 + i * 128; c = C["green"] if ok else C["red"]
        d.rounded_rectangle([360, y, 1560, y + 108], 20, fill=C["panel"], outline=lc(C["bg"], c, a), width=3)
        d.ellipse([390, y + 22, 454, y + 86], fill=lc(C["panel"], c, a))
        text_c(d, (422, y + 54), "✓" if ok else "X", F("Black", 40), C["bg"])
        d.text((490, y + 54), lab, font=F("Bold", 48), fill=lc(C["panel"], C["white"], a), anchor="lm")
        d.text((1530, y + 54), "NEED" if ok else "LIFE MONEY", font=F("ExtraBold", 36), fill=lc(C["panel"], c, a), anchor="rm")

def paycard(d, x, y, w, inc, needs, a, small=False, tag=""):
    left = inc - needs; half = left / 2
    rows = [("Take-home", money(inc), C["white"]), ("Real needs", "−" + money(needs), C["blue"]),
            ("Leftover", money(left), C["white"]), ("Future 50%", money(half), C["green"]), ("Life 50%", money(half), C["gold"])]
    rh = 92 if small else 112; fs = 40 if small else 50
    d.rounded_rectangle([x, y, x + w, y + rh * 5 + 60], 28, fill=C["panel"], outline=C["line"], width=3)
    for i, (k, v, c) in enumerate(rows):
        b = appear(a, 0.15 + 0.35 * i, 0.4) if not small else 1
        yy = y + 40 + i * rh + rh / 2
        if i == 2: d.line([(x + 30, yy - rh / 2), (x + w - 30, yy - rh / 2)], fill=C["line"], width=3)
        d.text((x + 40, yy), k, font=F("Medium", fs - 6), fill=lc(C["panel"], C["muted"], b), anchor="lm")
        d.text((x + w - 40, yy), v, font=F("Black", fs), fill=lc(C["panel"], c, b), anchor="rm")
    if tag:
        e = appear(a, 2.2) if not small else 1
        text_c(d, (x + w / 2, y + rh * 5 + 130), tag, F("Black", 64 if not small else 50), lc(C["bg"], C["green"], e))

def s_paycheck(d, t, dur, sc):
    text_c(d, (W / 2, 90), f"Example: {money(sc['inc'])} a month", F("ExtraBold", 62), C["white"])
    paycard(d, 510, 170, 900, sc["inc"], sc["needs"], t, tag=sc.get("tag", ""))

def s_three(d, t, dur, sc):
    text_c(d, (W / 2, 80), "The split grows with you", F("ExtraBold", 62), C["white"])
    for i, (inc, nd, tg) in enumerate([(1800, 1500, "≈ 8%"), (3000, 1880, "≈ 19%"), (4000, 2200, "22.5%")]):
        a = appear(t, 0.3 * i)
        if a > 0: paycard(d, 110 + i * 580, 150 + (1 - a) * 60, 540, inc, nd, 9, small=True, tag=tg + " saved")

def s_blank(d, t, dur, sc):
    n = sc["n"]; text_c(d, (W / 2, 120), "Now do yours", F("ExtraBold", 66), C["gold"])
    lines = ["My take-home:", "My real needs (60-day test):", "Leftover ÷ 2 = my future half:"]
    for i, l in enumerate(lines):
        a = appear(t, 0.3 + 1.2 * (i - (n - 1 if n > 1 else 0))) if i < n and (n == 1 or i > 0) else (1 if i < n else 0.25)
        y = 290 + i * 210; c = lc(C["bg"], C["white"], a)
        d.text((260, y), l, font=F("Bold", 56), fill=c, anchor="lm")
        d.line([(1180, y + 30), (1660, y + 30)], fill=lc(C["bg"], C["gold"], a), width=6)
        text_c(d, (1420, y - 10), "$", F("Black", 60), lc(C["bg"], C["muted"], a))

def s_badmonth(d, t, dur, sc):
    st = sc["stage"]; text_c(d, (W / 2, 90), "The bad month", F("ExtraBold", 62), C["red"])
    box(d, 260, 200, 560, 230, "Usual leftover", "$1,120", C["white"], 1)
    a = appear(t, 0.4)
    box(d, 260, 480, 560, 230, "Car repair", "−$1,040", C["red"], a)
    box(d, 1100, 330, 560, 260, "Leftover now", "$80", C["gold"], appear(t, 0.9) if st == 0 else 1)
    if st == 1:
        b = appear(t, 0.2); c2 = appear(t, 0.6)
        box(d, 1000, 660, 360, 230, "Future (floor)", "$50", C["green"], b)
        box(d, 1400, 660, 360, 230, "Life", "$30", C["gold"], c2)
        text_c(d, (W / 2, 990), "Fun shrinks first. Savings shrink last.", F("Bold", 52), lc(C["bg"], C["white"], appear(t, 1.4)))

def s_ladder(d, t, dur, sc):
    step = sc["step"]; text_c(d, (W / 2, 90), "Where the future half goes", F("ExtraBold", 62), C["white"])
    steps = [("1", "Buffer", "1 month of needs, separate savings"), ("2", "Expensive debt", "above ~10% interest, highest rate first"),
             ("3", "Long-term", "retirement, take any employer match")]
    for i, (n, hd, sub) in enumerate(steps):
        y = 840 - i * 230; x = 300 + i * 160; on = i + 1 <= step; cur = i + 1 == step
        a = appear(t, 0.2) if cur else (1 if on else 0)
        oc = lc(C["line"], C["gold"], a) if cur else (C["green"] if on else C["line"])
        d.rounded_rectangle([x, y - 180, x + 1100, y], 26, fill=C["panel"], outline=oc, width=5 if cur else 3)
        d.ellipse([x + 30, y - 135, x + 120, y - 45], fill=oc)
        text_c(d, (x + 75, y - 90), n, F("Black", 50), C["bg"])
        d.text((x + 160, y - 120), hd, font=F("ExtraBold", 56), fill=C["white"] if on or step == 0 else C["muted"], anchor="lm")
        d.text((x + 160, y - 55), sub, font=F("Medium", 38), fill=C["muted"], anchor="lm")

def s_weeks(d, t, dur, sc):
    tot, each = sc["total"], sc["each"]; b = appear(t, 1.2, 0.8)
    text_c(d, (W / 2, 210), f"{money(tot)} / month", F("Black", 120), lc(C["white"], C["muted"], b))
    for i in range(4):
        e = appear(t, 1.3 + 0.25 * i); x = 210 + i * 390
        if e > 0:
            d.rounded_rectangle([x, 440 + (1 - e) * 80, x + 330, 760 + (1 - e) * 80], 26, fill=C["panel"], outline=C["gold"], width=4)
            text_c(d, (x + 165, 560 + (1 - e) * 80), money(each), F("Black", 100), C["gold"])
            text_c(d, (x + 165, 690 + (1 - e) * 80), f"Week {i + 1}", F("Medium", 44), C["muted"])
    text_c(d, (W / 2, 900), "When the week's money is gone, the week is done.", F("Bold", 56), lc(C["bg"], C["white"], appear(t, 2.6)))

def s_months(d, t, dur, sc):
    st = sc["stage"]; vals = [2600, 3100, 2200, 2900, 3400, 2500]; low = min(vals)
    text_c(d, (W / 2, 90), "Pay that changes every month", F("ExtraBold", 60), C["white"])
    base, sc_ = 900, 0.18; ly = base - low * sc_
    for i, v in enumerate(vals):
        a = appear(t, 0.15 * i); x = 330 + i * 220; hh = v * sc_ * a
        islow = v == low
        c = C["gold"] if (st >= 1 and islow) else C["blue"]
        d.rounded_rectangle([x, base - hh, x + 160, base], 14, fill=c)
        if st == 2 and not islow and base - hh < ly - 4:
            e = appear(t, 0.4)
            d.rounded_rectangle([x, base - hh, x + 160, ly], 14, fill=lc(c, C["green"], e))
        text_c(d, (x + 80, base + 40), f"M{i + 1}", F("Medium", 34), C["muted"])
        text_c(d, (x + 80, base - hh - 30), money(v), F("Bold", 32), C["white"])
    if st >= 1:
        for k in range(0, 1400, 40): d.line([(300 + k, ly), (322 + k, ly)], fill=C["gold"], width=5)
        text_c(d, (W / 2, 180), "Budget on the lowest month  (dashed line)", F("Bold", 44), C["gold"])
    if st == 2:
        text_c(d, (W / 2, 1010), "Above the line → future half, until the buffer is full", F("Bold", 46), lc(C["bg"], C["green"], appear(t, 0.8)))

def s_grow(d, t, dur, sc):
    text_c(d, (W / 2, 90), "When prices go up", F("ExtraBold", 62), C["white"])
    x = clamp((t - 0.8) / max(1, dur - 3)); needs = 1880 + 220 * ease(x); inc = 3000; left = inc - needs
    bx, bw, by, bh = 260, 1400, 330, 170
    d.rounded_rectangle([bx, by, bx + bw, by + bh], 20, fill=C["panel"])
    nw = bw * needs / inc; fw = (bw - nw) / 2
    d.rounded_rectangle([bx, by, bx + nw, by + bh], 20, fill=C["blue"])
    d.rectangle([bx + nw, by, bx + nw + fw, by + bh], fill=C["green"])
    d.rounded_rectangle([bx + nw + fw, by, bx + bw, by + bh], 20, fill=C["gold"])
    text_c(d, (bx + nw / 2, by + bh / 2), f"Needs {money(needs)}", F("Black", 50), C["bg"])
    text_c(d, (bx + nw + fw / 2, by + bh / 2), money(left / 2), F("Black", 40), C["bg"])
    text_c(d, (bx + nw + fw * 1.5, by + bh / 2), money(left / 2), F("Black", 40), C["bg"])
    text_c(d, (W / 2, 640), "Needs up → leftover shrinks → both halves shrink together", F("Bold", 48), C["white"])
    text_c(d, (W / 2, 760), "No red overflow. Nothing to rebuild.", F("ExtraBold", 60), lc(C["bg"], C["green"], appear(t, 1.5)))

def s_summary(d, t, dur, sc):
    text_c(d, (W / 2, 90), "The leftover split, on one screen", F("ExtraBold", 60), C["gold"])
    rows = [("1", "Needs at real cost", "use the 60-day test", C["blue"]),
            ("2", "Leftover 50 / 50", "future you  ·  life now", C["white"]),
            ("3", "Future ≥ $50", "even in a bad month", C["green"]),
            ("4", "Future climbs the ladder", "buffer → expensive debt → long-term", C["green"]),
            ("5", "Life money weekly", "monthly ÷ 4", C["gold"])]
    for i, (n, hd, sub, c) in enumerate(rows):
        a = appear(t, 0.3 + (dur - 2) / 5 * i, 0.5); y = 180 + i * 165
        d.rounded_rectangle([260, y, 1660, y + 140], 22, fill=C["panel"], outline=lc(C["bg"], c, a), width=3)
        d.ellipse([290, y + 35, 360, y + 105], fill=lc(C["panel"], c, a))
        text_c(d, (325, y + 70), n, F("Black", 40), C["bg"])
        d.text((400, y + 50), hd, font=F("ExtraBold", 52), fill=lc(C["panel"], C["white"], a), anchor="lm")
        d.text((400, y + 108), sub, font=F("Medium", 36), fill=lc(C["panel"], C["muted"], a), anchor="lm")

def s_endcard2(d, t, dur, sc):
    a = appear(t)
    text_c(d, (W / 2, 160), "NEXT", F("Black", 70), lc(C["bg"], C["gold"], a))
    d.rounded_rectangle([210, 260, 1110, 770], 30, fill=C["panel"], outline=C["line"], width=4)
    l1, l2 = sc["next"]
    text_c(d, (660, 450), l1, F("Black", 76), C["white"]); text_c(d, (660, 550), l2, F("Black", 76), C["red"])
    text_c(d, (660, 670), sc["day"], F("Medium", 44), C["muted"])
    d.ellipse([1300, 330, 1700, 730], outline=C["line"], width=4)
    text_c(d, (1500, 530), "SUBSCRIBE", F("ExtraBold", 50), C["white"])

R.FUN.update(pie3=s_pie3, cards=s_cards, drainsave=s_drainsave, flow=s_flow, checklist=s_checklist, paycheck=s_paycheck,
             three=s_three, blank=s_blank, badmonth=s_badmonth, ladder=s_ladder, weeks=s_weeks, months=s_months,
             grow=s_grow, summary=s_summary, endcard=s_endcard2)
CONT = ("drainsave", "grow", "stack", "summary", "paycheck", "blank")

def render_scene(spec, i, dur, out, t_off, t_total):
    import subprocess
    from PIL import ImageDraw
    sc = spec.SCENES[i]; n = int(round(dur * R.FPS))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(R.FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    last = None
    for f in range(n):
        t = f / R.FPS
        static = sc["v"] not in CONT and t >= 3.5
        if static and last is not None: base = last
        else:
            base = R.background(); d = ImageDraw.Draw(base)
            if sc["v"] == "stack": s_stack(d, spec, t, dur, sc)
            else: R.FUN[sc["v"]](d, t, dur, sc)
            last = base if static or t + 1 / R.FPS >= 3.5 else None
        im = base.copy(); d = ImageDraw.Draw(im)
        d.rectangle([0, H - 8, int(W * (t_off + t) / t_total), H], fill=C["gold"])
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    spec_path, build = sys.argv[1], sys.argv[2]
    s = importlib.util.spec_from_file_location("s", spec_path); spec = importlib.util.module_from_spec(s); s.loader.exec_module(spec)
    durs = json.load(open(f"{build}/audio/durs.json"))
    idx = [int(x) for x in sys.argv[3:]] or range(len(durs))
    os.makedirs(f"{build}/video", exist_ok=True); total = sum(durs)
    for i in idx:
        render_scene(spec, i, durs[i], f"{build}/video/s{i:02d}.mp4", sum(durs[:i]), total)
        print("done", i, flush=True)
