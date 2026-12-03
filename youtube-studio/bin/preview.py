import sys, json, importlib.util
sys.path.insert(0, sys.argv[3])
import render as R
from PIL import Image, ImageDraw
s = importlib.util.spec_from_file_location("s", sys.argv[1]); spec = importlib.util.module_from_spec(s); s.loader.exec_module(spec)
durs = json.load(open(sys.argv[2] + "/audio/durs.json"))
ims = []
for i, sc in enumerate(spec.SCENES):
    t = durs[i] * 0.8
    im = R.background(); d = ImageDraw.Draw(im)
    if sc["v"] == "table": R.s_table(d, t, durs[i], sc, spec.ROWS)
    else: R.FUN[sc["v"]](d, t, durs[i], sc)
    ImageDraw.Draw(im).text((20, 20), str(i), fill=(255, 0, 0), font=R.F("Black", 60))
    ims.append(im.resize((480, 270)))
cols = 6; rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (480 * cols, 270 * rows))
for k, im in enumerate(ims): sheet.paste(im, ((k % cols) * 480, (k // cols) * 270))
sheet.save(sys.argv[4])
