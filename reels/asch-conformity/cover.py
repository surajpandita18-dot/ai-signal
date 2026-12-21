from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'; f=ImageFont.truetype(F,124)
im=Image.open('full/01.png').convert('RGB'); d=ImageDraw.Draw(im,'RGBA')
d.rectangle((0,1060,1080,1520),fill=(0,0,0,110))
for y,parts in [(1120,[("You'd follow",(255,255,255))]),(1270,[("the ",(255,255,255)),("room.",(255,228,0))])]:
    w=sum(d.textlength(s,font=f) for s,_ in parts); x=(1080-w)/2
    for s,c in parts: d.text((x,y),s,font=f,fill=c,stroke_width=6,stroke_fill=(0,0,0)); x+=d.textlength(s,font=f)
im.save('cover.png'); im.resize((540,960)).save('cover_small.jpg',quality=88)
