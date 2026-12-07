import sys, json, importlib.util, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render2 as R2, render as R
from PIL import Image, ImageDraw
s = importlib.util.spec_from_file_location("s", sys.argv[1]); spec = importlib.util.module_from_spec(s); s.loader.exec_module(spec)
dp = sys.argv[2] + "/audio/durs.json"
durs = json.load(open(dp)) if os.path.exists(dp) else [10.0] * len(spec.SCENES)
ims = []
for i, sc in enumerate(spec.SCENES):
    t = durs[i] * 0.85
    im = R.background(); d = ImageDraw.Draw(im)
    if sc["v"] == "stack": R2.s_stack(d, spec, t, durs[i], sc)
    else: R.FUN[sc["v"]](d, t, durs[i], sc)
    ImageDraw.Draw(im).text((20, 20), str(i), fill=(255, 0, 0), font=R.F("Black", 60))
    if len(sys.argv) > 4: im.save(f"{sys.argv[4]}_{i:02d}.png")
    ims.append(im.resize((480, 270)))
cols = 6; rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (480 * cols, 270 * rows))
for k, im in enumerate(ims): sheet.paste(im, ((k % cols) * 480, (k // cols) * 270))
sheet.save(sys.argv[3])
