import sys
from PIL import Image, ImageDraw, ImageFont
FD="/usr/share/fonts/opentype/inter/"; F=lambda w,s: ImageFont.truetype(FD+f"Inter-{w}.otf", s)
BG=(11,27,51); BG2=(16,38,70); PANEL=(22,48,86); LINE=(44,72,112); WHITE=(245,247,250); MUTED=(143,163,191)
GOLD=(245,184,65); GREEN=(46,204,113); RED=(231,76,60); BLUE=(80,160,255)
out=sys.argv[1]
# ---------- avatar 800x800: calendar page, last day gold, "$" ----------
A=800; im=Image.new("RGB",(A,A),BG); d=ImageDraw.Draw(im)
for y in range(A): d.line([(0,y),(A,y)],fill=tuple(int(BG2[i]+(BG[i]-BG2[i])*y/A) for i in range(3)))
x0,y0,x1,y1=150,180,650,660
d.rounded_rectangle([x0,y0,x1,y1],56,fill=PANEL,outline=LINE,width=10)
d.rounded_rectangle([x0,y0,x1,y0+110],56,fill=GOLD); d.rectangle([x0,y0+60,x1,y0+110],fill=GOLD)
for cx in (280,520): d.rounded_rectangle([cx-18,y0-50,cx+18,y0+40],18,fill=WHITE)
d.text((A/2,y0+300),"$",font=F("Black",280),fill=WHITE,anchor="mm")
# small progress bar under the $
im.save(f"{out}/avatar.png")
# ---------- banner 2560x1440, safe area 1546x423 centred ----------
W,H=2560,1440; im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
for y in range(H): d.line([(0,y),(W,y)],fill=tuple(int(BG2[i]+(BG[i]-BG2[i])*y/H) for i in range(3)))
# decorative budget rows across the full width (only visible on TV / wide desktop)
import random; random.seed(7)
for r in range(14):
    y=40+r*100
    if 470<y<970: continue
    x=40
    while x<W:
        w=random.choice([180,260,340,420]); c=random.choice([PANEL,PANEL,PANEL,LINE])
        d.rounded_rectangle([x,y,x+w,y+60],18,fill=c); x+=w+30
sx,sy=(W-1546)//2,(H-423)//2  # 507, 508
d.rounded_rectangle([sx-60,sy-40,sx+1546+60,sy+423+40],40,fill=BG)
# left block: name + tagline
d.text((sx,sy+20),"TIGHT MONTH",font=F("Black",150),fill=WHITE)
d.text((sx+6,sy+205),"Budgets that fit real paychecks.",font=F("SemiBold",62),fill=GOLD)
d.text((sx+6,sy+300),"New videos  Mon · Wed · Fri",font=F("Medium",48),fill=MUTED)
# right block: mini 3-bar chart (needs / future / life)
bx=sx+1546-330; base=sy+400
for i,(h,c) in enumerate([(300,BLUE),(150,GREEN),(150,GOLD)]):
    d.rounded_rectangle([bx+i*115,base-h,bx+i*115+85,base],18,fill=c)
im.save(f"{out}/banner.png")
# preview of how the banner shows on mobile (safe area only)
im.crop((sx,sy,sx+1546,sy+423)).save(f"{out}/banner_mobile_preview.png")
