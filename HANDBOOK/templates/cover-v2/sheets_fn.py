from PIL import Image, ImageDraw, ImageFont
F='/Users/surajpandita/Projects/ai-signal/tools/reelkit/fonts/'
def font(w,s): return ImageFont.truetype(F+f'inter-latin-{w}-normal.woff2',s)
def feed(im):
    im=im.convert('RGB').resize((540,960),Image.LANCZOS)
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for i in range(220):  # bottom gradient like IG
        d.line([(0,960-i),(540,960-i)],fill=(0,0,0,int(150*(1-i/220))))
    # right icons
    for k,y in enumerate([560,640,720,800]):
        d.ellipse([488,y,520,y+32],outline=(255,255,255,235),width=3)
    # top bar
    d.text((20,22),'Reels',font=font(700,26),fill=(255,255,255,255))
    d.ellipse([20,840,56,876],fill=(200,200,200,255))
    d.text((66,846),'thinksafari  ·  Follow',font=font(600,20),fill=(255,255,255,255))
    d.text((20,888),'caption text goes here ... more',font=font(400,18),fill=(255,255,255,220))
    d.rectangle([20,920,300,930],fill=(255,255,255,90))
    return Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
def grid(im,w=360):
    im=im.convert('RGB').crop((0,240,1080,1680)); return im.resize((w,int(w*4/3)),Image.LANCZOS)
