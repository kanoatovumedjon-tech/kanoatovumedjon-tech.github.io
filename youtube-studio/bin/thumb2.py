import sys
from PIL import Image, ImageDraw, ImageFont
FD="/usr/share/fonts/opentype/inter/"
F=lambda w,s: ImageFont.truetype(FD+f"Inter-{w}.otf", s)
W,H=1280,720
im=Image.new("RGB",(W,H),(11,27,51)); d=ImageDraw.Draw(im)
for y in range(H): d.line([(0,y),(W,y)],fill=(int(16-5*y/H),int(38-11*y/H),int(70-19*y/H)))
# left: big crossed-out 50/30/20
d.text((50,50),"YOUR RENT",font=F("Black",128),fill=(245,247,250))
d.text((50,200),"WON'T FIT",font=F("Black",132),fill=(231,76,60))
# right: overflowing needs pie
cx,cy,r=1075,330,175
d.pieslice([cx-r,cy-r,cx+r,cy+r],-90,90,fill=(231,76,60),outline=(11,27,51),width=8)
d.pieslice([cx-r,cy-r,cx+r,cy+r],90,198,fill=(245,184,65),outline=(11,27,51),width=8)
d.pieslice([cx-r,cy-r,cx+r,cy+r],198,270,fill=(46,204,113),outline=(11,27,51),width=8)
d.rounded_rectangle([960,520,1200,620],22,fill=(70,25,30),outline=(231,76,60),width=5)
d.text((1080,570),"RENT",font=F("Black",60),fill=(231,76,60),anchor="mm")
# bottom card: the fix
d.rounded_rectangle([50,470,880,660],30,fill=(22,48,86),outline=(245,184,65),width=7)
d.text((465,565),"$1,880 > $1,500",font=F("Black",84),fill=(245,184,65),anchor="mm")
im.save(sys.argv[1],quality=92)
