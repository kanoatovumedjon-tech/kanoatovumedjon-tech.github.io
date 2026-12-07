# Photo-based channel art: avatar + banner from Higgsfield photos.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD="/usr/share/fonts/opentype/inter/"; F=lambda w,s: ImageFont.truetype(FD+f"Inter-{w}.otf", s)
WHITE=(245,247,250); GOLD=(245,184,65); MUTED=(190,200,215)
src, out = sys.argv[1], sys.argv[2]
# avatar: hands + notebook, centred square crop, slight warmth kept
a=Image.open(f"{src}/a1.png").convert("RGB")
w,h=a.size; c=int(w*0.86); l=int(w*0.10); t=int(h*0.08)
a=a.crop((l,t,l+c,t+c)).resize((800,800),Image.LANCZOS)
a=ImageEnhance.Contrast(a).enhance(1.08); a.save(f"{out}/avatar_photo.png")
# banner: night kitchen photo, text in safe area
b=Image.open(f"{src}/b3.png").convert("RGB")
W,H=2560,1440; s=H/b.size[1]; b=b.resize((round(b.size[0]*s),H),Image.LANCZOS)
x=b.size[0]-W; b=b.crop((x,0,x+W,H)).filter(ImageFilter.GaussianBlur(0.6))
ov=Image.new("L",(W,H),0); od=ImageDraw.Draw(ov)
for xx in range(W): od.line([(xx,0),(xx,H)],fill=int(150*max(0,1-xx/1700)))
b=Image.composite(Image.new("RGB",(W,H),(6,12,24)),b,ov)
d=ImageDraw.Draw(b); sx,sy=560,520
d.text((sx,sy),"TIGHT MONTH",font=F("Black",150),fill=WHITE)
d.text((sx+4,sy+190),"Budgets that fit real paychecks.",font=F("SemiBold",62),fill=GOLD)
d.text((sx+4,sy+285),"New videos  Mon · Wed · Fri",font=F("Medium",48),fill=MUTED)
b.save(f"{out}/banner_photo.png", optimize=True)
b.crop((507,508,507+1546,508+423)).save(f"{out}/banner_photo_mobile.png")
