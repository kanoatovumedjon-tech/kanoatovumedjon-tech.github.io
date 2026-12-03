import sys
from PIL import Image, ImageDraw, ImageFont
FD="/usr/share/fonts/opentype/inter/"
F=lambda w,s: ImageFont.truetype(FD+f"Inter-{w}.otf", s)
W,H=1280,720
im=Image.new("RGB",(W,H),(11,27,51)); d=ImageDraw.Draw(im)
for y in range(H): d.line([(0,y),(W,y)],fill=(int(16-5*y/H),int(38-11*y/H),int(70-19*y/H)))
d.text((60,70),"BROKE BY",font=F("Black",128),fill=(245,247,250))
d.text((60,215),"DAY 12?",font=F("Black",170),fill=(231,76,60))
# money card
d.rounded_rectangle([60,470,640,650],28,fill=(22,48,86),outline=(245,184,65),width=6)
d.text((350,560),"$2,000",font=F("Black",110),fill=(245,247,250),anchor="mm")
d.text((710,560),"→",font=F("Black",110),fill=(245,184,65),anchor="mm")
# draining calendar bar on the right
x0,y0=780,90
for i in range(12):
    r,c=divmod(i,4); x=x0+c*115; y=y0+r*130
    red = i==11
    d.rounded_rectangle([x,y,x+100,y+110],16,fill=(231,76,60) if red else (22,48,86),outline=(44,72,112),width=3)
    d.text((x+50,y+55),str(i+1),font=F("Black",52),fill=(245,247,250) if red else (143,163,191),anchor="mm")
d.rounded_rectangle([780,500,1220,650],28,fill=(70,25,30),outline=(231,76,60),width=6)
d.text((1000,575),"$0",font=F("Black",120),fill=(231,76,60),anchor="mm")
im.save(sys.argv[1],quality=92)
