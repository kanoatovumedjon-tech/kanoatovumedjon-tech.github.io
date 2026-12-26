# Video 7 photo thumbnail: woman checking her phone in the kitchen (C1) + short text on the left.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
FD="/usr/share/fonts/opentype/inter/"; F=lambda w,s: ImageFont.truetype(FD+f"Inter-{w}.otf", s)
src, out = sys.argv[1], sys.argv[2]
W,H=1280,720
im=Image.open(src).convert("RGB"); s=max(W/im.width,H/im.height)
im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
y=(im.height-H)//2; im=im.crop((0,y,W,y+H)); bg=Image.new('RGB',(W,H),(8,12,22)); bg.paste(im.crop((0,0,W-360,H)),(360,0)); im=bg
im=ImageEnhance.Contrast(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(1.1)
mask=Image.new("L",(W,H),0); md=ImageDraw.Draw(mask)
for xx in range(W): md.line([(xx,0),(xx,H)],fill=int(255 if xx<380 else 235*max(0,1-(xx-380)/460)**0.8))
im=Image.composite(Image.new("RGB",(W,H),(8,12,22)),im,mask)
d=ImageDraw.Draw(im)
def stroke(xy,t,f,fill): d.text(xy,t,font=f,fill=fill,stroke_width=6,stroke_fill=(0,0,0))
stroke((48,120),"$1,378 OR $5,050?",F("Black",118),(255,255,255))
stroke((48,262),"WHICH WORKS?",F("Black",124),(235,64,52))
f=F("ExtraBold",50); t="5 SAVINGS CHALLENGES, LOW INCOME"; w=d.textlength(t,font=f)
d.rounded_rectangle([48,440,48+w+56,548],18,fill=(8,12,22),outline=(245,184,65),width=6)
d.text((76,494),t,font=f,fill=(245,184,65),anchor="lm")
im.save(out,quality=92)
