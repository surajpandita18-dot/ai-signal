# cover: scene 1 pushed down under a black top, 2-line title inside the 3:4 grid crop (y 240-1680)
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'
im=Image.open('full/01.png').convert('RGB')
c=Image.new('RGB',(1080,1920),(0,0,0)); c.paste(im,(0,560))
g=Image.new('L',(1080,1920),0); d=ImageDraw.Draw(g)
for y in range(560,860): d.line([(0,y),(1080,y)],fill=int(255*(1-(y-560)/300)))
c.paste(Image.new('RGB',(1080,1920),(0,0,0)),(0,0),g)
d=ImageDraw.Draw(c); f=ImageFont.truetype(F,104)
for y,s,col in [(300,'You got 88%.',(255,255,255)),(430,"Sharma ji's son?",(255,214,0))]:
    w=d.textlength(s,font=f); d.text(((1080-w)/2,y),s,font=f,fill=col)
c.save('cover_full.jpg',quality=92); c.resize((540,960),Image.LANCZOS).save('review/cover.jpg',quality=88)
