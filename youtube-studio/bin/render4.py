"""Video 3 scene types on top of render3 (photo edition).
   python render4.py SPEC.py BUILD_DIR PHOTO_DIR [idx...]"""
import sys, os, json, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
import render3 as R3
R = R3.R; R2 = R3.R2; C, W, H = R.C, R.W, R.H
F, text_c, appear, lc, fit_font = R.F, R.text_c, R.appear, R.lc, R.fit_font
FEES = ["Maintenance", "Overdraft", "ATM", "Foreign transaction", "Paper statement", "Inactivity", "Returned payment"]

def s_list7(d, t, dur, sc):
    n = sc.get("n", 0)
    text_c(d, (W / 2, 95), "7 fees to check", F("ExtraBold", 60), C["gold"])
    for i, name in enumerate(FEES):
        a = appear(t, 0.15 + (0.25 if n == 0 else min(0.55, (dur - 2) / 7)) * i)
        y = 170 + i * 120; done = i < n
        c = C["green"] if done else C["line"]
        d.rounded_rectangle([460, y, 1460, y + 100], 20, fill=C["panel"], outline=lc(C["bg"], c, a), width=3)
        d.rounded_rectangle([490, y + 22, 546, y + 78], 10, outline=lc(C["panel"], C["muted"], a), width=4)
        if done: text_c(d, (518, y + 50), "✓", F("Black", 44), lc(C["panel"], C["green"], a))
        d.text((580, y + 50), f"{i + 1}.  {name}", font=F("Bold", 48), fill=lc(C["panel"], C["white"], a), anchor="lm")
        if i == 3: d.text((1430, y + 50), "nobody checks", font=F("ExtraBold", 32), fill=lc(C["panel"], C["gold"], a), anchor="rm")

def s_search(d, t, dur, sc):
    words = ["fee", "charge", "service", "item"]
    text_c(d, (W / 2, 150), "Search your banking app for:", F("ExtraBold", 60), C["gold"])
    d.rounded_rectangle([460, 260, 1460, 380], 60, fill=C["panel"], outline=C["line"], width=4)
    k = min(len(words) - 1, int(max(t - 0.3, 0) / max((dur - 1.5) / 4, 0.6)))
    d.ellipse([515, 290, 565, 340], outline=C["muted"], width=7); d.line([558, 333, 585, 360], fill=C["muted"], width=9)
    d.text((620, 320), words[k], font=F("Bold", 64), fill=C["white"], anchor="lm")
    for i, w in enumerate(words):
        a = appear(t, 0.3 + i * max((dur - 1.5) / 4, 0.6)); x = 380 + i * 300
        d.rounded_rectangle([x, 470, x + 260, 570], 50, fill=C["panel"], outline=lc(C["bg"], C["gold"], a), width=3)
        text_c(d, (x + 130, 520), f"\"{w}\"", F("ExtraBold", 46), lc(C["panel"], C["white"], a))
    a = appear(t, dur - 2.2)
    text_c(d, (W / 2, 720), "Write down:  date  ·  name  ·  amount", F("Medium", 52), lc(C["bg"], C["muted"], a))

def s_stmt(d, t, dur, sc):
    rows, hi = sc["rows"], sc["hi"]
    x0, x1, y0 = 330, 1590, 190
    d.rounded_rectangle([x0, y0 - 90, x1, y0 + 120 * len(rows) + 40], 24, fill=(245, 244, 238))
    d.text((x0 + 50, y0 - 40), sc.get("head", "ACCOUNT ACTIVITY"), font=F("ExtraBold", 40), fill=(60, 70, 90), anchor="lm")
    d.text((x1 - 50, y0 - 40), sc.get("note", "example"), font=F("Medium", 34), fill=(130, 135, 150), anchor="rm")
    for i, (dt, name, amt) in enumerate(rows):
        a = appear(t, 0.2 + 0.25 * i); y = y0 + 20 + i * 120
        if i == hi:
            h = appear(t, 1.4, 0.4)
            if h > 0: d.rectangle([x0 + 20, y, x0 + 20 + int((x1 - x0 - 40) * h), y + 100], fill=(255, 228, 150))
        ink = lc((245, 244, 238), (30, 36, 50), a)
        d.text((x0 + 50, y + 50), dt, font=F("Medium", 42), fill=lc((245, 244, 238), (110, 115, 130), a), anchor="lm")
        d.text((x0 + 250, y + 50), name, font=F("Bold" if i == hi else "Medium", 46), fill=ink, anchor="lm")
        red = amt.startswith("-") and i == hi
        d.text((x1 - 50, y + 50), amt, font=F("ExtraBold" if i == hi else "Medium", 46), fill=lc((245, 244, 238), (200, 40, 30) if red else (30, 36, 50), a), anchor="rm")
        if i < len(rows) - 1: d.line([x0 + 40, y + 110, x1 - 40, y + 110], fill=(220, 218, 210), width=2)

def s_math(d, t, dur, sc):
    c = R.col(sc.get("color", "red"))
    a = appear(t, 0.1); b = appear(t, 0.9)
    text_c(d, (W / 2, H / 2 - 120), sc["left"], fit_font(d, sc["left"], "Bold", 1500, 110), lc(C["bg"], C["white"], a))
    text_c(d, (W / 2, H / 2 + 10), "=", F("Black", 90), lc(C["bg"], C["muted"], b))
    text_c(d, (W / 2, H / 2 + 150 + (1 - b) * 40), sc["right"], fit_font(d, sc["right"], "Black", 1500, 150), lc(C["bg"], c, b))
    text_c(d, (W / 2, H - 110), "example numbers", F("Medium", 38), lc(C["bg"], C["muted"], b))

def s_toggle(d, t, dur, sc):
    rows, start = sc["rows"], sc.get("start", 0)
    text_c(d, (W / 2, 200), sc.get("title", "Settings"), F("ExtraBold", 60), C["gold"])
    for i, (lab, on) in enumerate(rows):
        a = 1 if i < start else appear(t, 0.3 + 0.4 * (i - start)); y = 320 + i * 170
        if a <= 0: continue
        d.rounded_rectangle([360, y, 1560, y + 140], 24, fill=C["panel"], outline=lc(C["bg"], C["line"], a), width=3)
        d.text((410, y + 70), lab, font=fit_font(d, lab, "Bold", 850, 50), fill=lc(C["panel"], C["white"], a), anchor="lm")
        flip = 1 if i < start else appear(t, 0.9 + 0.4 * (i - start), 0.35)
        c = C["green"] if on else C["muted"]  # recommended state; OFF rows grey
        tc = lc(C["line"], c, flip)
        d.rounded_rectangle([1330, y + 38, 1490, y + 102], 32, fill=tc)
        kx = 1362 + (96 * flip if on else 96 * (1 - flip))
        d.ellipse([kx - 26, y + 44, kx + 26, y + 96], fill=C["white"])
        d.text((1300, y + 70), "ON" if on else "OFF", font=F("ExtraBold", 40), fill=lc(C["panel"], c, flip), anchor="rm")

def s_tally(d, t, dur, sc):
    rows = sc["rows"]; step = (dur - 2.5) / len(rows); vc = R.col(sc.get("color", "red"))
    text_c(d, (W / 2, 110), sc.get("title", "What it adds up to (example)"), F("ExtraBold", 58), C["gold"])
    tot = 0
    for i, (lab, v) in enumerate(rows):
        a = appear(t, 0.4 + step * i); y = 200 + i * 118
        if a > 0.5: tot += v
        d.text((480, y + 50), lab, font=F("Bold", 50), fill=lc(C["bg"], C["white"], a), anchor="lm")
        d.text((1440, y + 50), f"${v:,}", font=F("ExtraBold", 54), fill=lc(C["bg"], vc, a), anchor="rm")
    y = 200 + len(rows) * 118 + 20
    d.line([480, y, 1440, y], fill=C["line"], width=4)
    d.text((480, y + 70), sc.get("total", "Per year"), font=F("Black", 60), fill=C["white"], anchor="lm")
    d.text((1440, y + 70), f"${tot:,}", font=F("Black", 72), fill=vc, anchor="rm")

def s_quote(d, t, dur, sc):
    lines = sc["text"].split("\n"); sub = sc.get("sub", "")
    lh = 120; total = len(lines) * lh; y0 = H / 2 - total / 2 - (40 if sub else 0)
    a = appear(t, 0, 0.5)
    d.rounded_rectangle([260, y0 - 60, 1660, y0 + total + 40], 30, fill=lc(C["bg"], C["panel"], a), outline=lc(C["bg"], C["gold"], a), width=4)
    for i, l in enumerate(lines):
        b = appear(t, 0.15 + 0.2 * i)
        text_c(d, (W / 2, y0 + i * lh + lh / 2 - 10), l, fit_font(d, l, "ExtraBold", 1300, 84), lc(C["panel"], C["white"], b))
    if sub:
        b = appear(t, 0.3 + 0.2 * len(lines))
        text_c(d, (W / 2, y0 + total + 110), sub, F("Medium", 52), lc(C["bg"], C["muted"], b))

STEPS_TITLE = ["5 steps to one month ahead"]
STEPS = ["A $200 starter cushion", "Find the first $100", "The payday skim", "The windfall rule", "The switch"]

def s_steps(d, t, dur, sc):
    n = sc.get("n", 0); alld = n > len(STEPS)
    text_c(d, (W / 2, 110), "The whole plan" if alld else STEPS_TITLE[0], F("ExtraBold", 60), C["gold"])
    for i, name in enumerate(STEPS):
        step = 0.15 if n in (0,) else (min(0.9, (dur - 1.5) / 5) if alld else 0.08)
        gap = min(150, 860 // len(STEPS)); bh = gap - 25 if gap == 150 else gap - 16; m = bh // 2
        a = appear(t, 0.1 + step * i); y = 200 + i * gap
        done = alld or i < n - 1; cur = (not alld) and i == n - 1
        c = C["gold"] if cur else (C["green"] if done else C["line"])
        fill = lc(C["panel"], (60, 52, 20), 0.5) if cur else C["panel"]
        d.rounded_rectangle([420, y, 1500, y + bh], 22, fill=fill, outline=lc(C["bg"], c, a), width=4 if cur else 3)
        r = min(40, m - 12); d.ellipse([490 - r, y + m - r, 490 + r, y + m + r], fill=lc(C["panel"], c, a))
        text_c(d, (490, y + m), "✓" if done else str(i + 1), F("Black", 48 if r == 40 else 40), lc(c, C["bg"] if (done or cur) else C["white"], a))
        dim = (not done and not cur and n > 0)
        d.text((570, y + m), name, font=F("Bold", 54 if gap == 150 else 48), fill=lc(C["panel"], C["muted"] if dim else C["white"], a), anchor="lm")
        if cur: d.text((1470, y + m), "NOW", font=F("Black", 40), fill=lc(fill, C["gold"], appear(t, 0.5)), anchor="rm")

def s_timeline2(d, t, dur, sc):
    text_c(d, (W / 2, 120), "Bills come first (example)", F("ExtraBold", 60), C["gold"])
    x0, x1, y = 260, 1660, 520
    a = appear(t, 0.1)
    d.line([x0, y, x1, y], fill=lc(C["bg"], C["line"], a), width=6)
    for k in range(0, 31, 5):
        x = x0 + (x1 - x0) * k / 30
        d.line([x, y - 12, x, y + 12], fill=lc(C["bg"], C["line"], a), width=4)
        text_c(d, (x, y + 50), f"day {k or 1}", F("Medium", 32), lc(C["bg"], C["muted"], a))
    bills = [(1, "Rent", "-$950"), (5, "Phone", "-$60"), (8, "Utilities", "-$140")]
    for pas in (0, 1):
        for i, (dd, lab, amt) in enumerate(bills):
            b = appear(t, 0.6 + 0.6 * i); x = x0 + (x1 - x0) * dd / 30
            if b <= 0: continue
            yy = y - 80 - i * 95 - (1 - b) * 30
            if pas == 0: d.line([x, yy + 38, x, y], fill=lc(C["bg"], C["red"], b), width=3); continue
            d.rounded_rectangle([x - 10, yy - 38, x + 300, yy + 38], 16, fill=C["panel"], outline=lc(C["bg"], C["red"], b), width=3)
            d.text((x + 10, yy), f"{lab}  {amt}", font=F("Bold", 40), fill=lc(C["panel"], C["red"], b), anchor="lm")
    b = appear(t, 2.6); x = x0 + (x1 - x0) * 15 / 30
    if b > 0:
        yy = y + 150 + (1 - b) * 30
        d.line([x, y, x, yy - 40], fill=lc(C["bg"], C["green"], b), width=3)
        d.rounded_rectangle([x - 20, yy - 40, x + 330, yy + 40], 16, fill=C["panel"], outline=lc(C["bg"], C["green"], b), width=3)
        d.text((x, yy), "Payday  +$1,300", font=F("Bold", 40), fill=lc(C["panel"], C["green"], b), anchor="lm")
    c = appear(t, 4.0)
    if c > 0:
        xa, xb = x0 + (x1 - x0) * 1 / 30, x
        d.rectangle([xa, y - 6, xb, y + 6], fill=lc(C["line"], C["red"], c))
        text_c(d, (W / 2, H - 90), "The gap: bills before pay", F("ExtraBold", 54), lc(C["bg"], C["white"], c))

def s_checklist3(d, t, dur, sc):
    items = sc["items"]; step = max(0.6, (dur - 2) / len(items))
    text_c(d, (W / 2, 190), sc["title"], fit_font(d, sc["title"], "ExtraBold", 1500, 62), C["gold"])
    for i, it in enumerate(items):
        a = appear(t, 0.3 + step * i); y = 300 + i * 190
        d.rounded_rectangle([330, y, 1590, y + 150], 24, fill=C["panel"], outline=lc(C["bg"], C["line"], a), width=3)
        chk = appear(t, 0.7 + step * i, 0.3)
        d.rounded_rectangle([370, y + 40, 440, y + 110], 12, outline=lc(C["panel"], C["green"] if chk > 0 else C["muted"], a), width=5)
        if chk > 0: text_c(d, (405, y + 75), "✓", F("Black", 56), lc(C["panel"], C["green"], chk))
        d.text((480, y + 75), it, font=fit_font(d, it, "Bold", 1060, 56), fill=lc(C["panel"], C["white"], a), anchor="lm")

def s_fill(d, t, dur, sc):
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    # $40/week, ~4.33 weeks a month; $600 refund in March
    vals, v = [], 0
    for i in range(6):
        v += 40 * 52 / 12 + (600 if i == 2 else 0); vals.append(v)
    goal, top = 1500, 1800
    text_c(d, (W / 2, 100), "Filling the month (example)", F("ExtraBold", 58), C["gold"])
    bx0, by0, bx1, by1 = 360, 190, 1560, 880
    gy = by1 - (by1 - by0) * goal / top
    for k in range(6):
        a = appear(t, 0.3 + k * max(0.5, (dur - 2.5) / 6))
        cx = bx0 + 40 + k * 200; h = (by1 - by0) * vals[k] / top * a
        c = C["green"] if vals[k] >= goal else (C["gold"] if k == 2 else C["green"])
        if h > 0: d.rounded_rectangle([cx, by1 - h, cx + 130, by1], 12, fill=lc(C["bg"], c, min(1, a * 1.5)))
        text_c(d, (cx + 65, by1 + 40), months[k], F("Bold", 40), C["muted"])
        if a > 0.6: text_c(d, (cx + 65, by1 - h - 35), f"${int(round(vals[k], -1)):,}", F("ExtraBold", 38), C["white"])
        if k == 2 and a > 0.6: text_c(d, (cx + 65, by1 - h - 80), "+$600 refund", F("ExtraBold", 34), C["gold"])
    for x in range(bx0, bx1, 40): d.line([x, gy, x + 22, gy], fill=C["red"], width=4)
    d.text((bx0, gy - 30), "One month: $1,500", font=F("ExtraBold", 38), fill=C["red"], anchor="lm")
    f = appear(t, dur - 1.8)
    if f > 0: text_c(d, (W / 2, 1030), "One month ahead by June", F("Black", 56), lc(C["bg"], C["green"], f))

def s_compare(d, t, dur, sc):
    rows = sc["rows"]; mx = max(r[1] for r in rows)
    text_c(d, (W / 2, 150), "Months to pay off $3,000 (example)", F("ExtraBold", 58), C["gold"])
    y0 = H / 2 - len(rows) * 95 + 60
    for i, (lab, mo, note) in enumerate(rows):
        a = appear(t, 0.3 + 0.7 * i, 0.9); y = y0 + i * 190
        c = C["red"] if i == 0 else C["green"]
        d.text((260, y), lab, font=F("Bold", 48), fill=lc(C["bg"], C["white"], min(1, a * 2)), anchor="lm")
        w = int(1100 * mo / mx * a)
        d.rounded_rectangle([260, y + 40, 260 + max(w, 30), y + 110], 14, fill=lc(C["bg"], c, min(1, a * 2)))
        if a > 0.3:
            m = int(round(mo * a)); yrs = f"  ({m / 12:.1f} yrs)"
            d.text((260 + max(w, 30) + 24, y + 75), f"{m} months{yrs}", font=F("ExtraBold", 44), fill=c, anchor="lm")
        if a >= 1: d.text((1660, y), note, font=F("Medium", 40), fill=C["muted"], anchor="rm")

R.FUN.update(list7=s_list7, search=s_search, stmt=s_stmt, math=s_math, toggle=s_toggle, tally=s_tally, quote=s_quote,
             steps=s_steps, timeline2=s_timeline2, checklist3=s_checklist3, fill=s_fill, compare=s_compare)
R2.CONT = R2.CONT + ("list7", "search", "tally", "steps", "fill", "timeline2", "compare", "checklist3")

if __name__ == "__main__":
    spec_path, build, pdir = sys.argv[1:4]
    s = importlib.util.spec_from_file_location("s", spec_path); spec = importlib.util.module_from_spec(s); s.loader.exec_module(spec)
    if hasattr(spec, "STEPS"): STEPS[:] = spec.STEPS
    if hasattr(spec, "STEPS_TITLE"): STEPS_TITLE[0] = spec.STEPS_TITLE
    durs = json.load(open(f"{build}/audio/durs.json")); ks = R3.keys_for(spec)
    idx = [int(x) for x in sys.argv[4:]] or range(len(durs))
    os.makedirs(f"{build}/video", exist_ok=True); total = sum(durs)
    for i in idx:
        R3.render_scene(spec, pdir, i, ks[i], durs[i], f"{build}/video/s{i:02d}.mp4", sum(durs[:i]), total)
        print("done", i, flush=True)
