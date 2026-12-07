import sys,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
s=ort.InferenceSession(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'kmodel','birefnet_lite.onnx'),providers=['CPUExecutionProvider'])
inp=s.get_inputs()[0];print(inp.name,inp.shape)
for src,dst in zip(sys.argv[1::2],sys.argv[2::2]):
    im=Image.open(src).convert('RGB');x=np.asarray(im.resize((1024,1024),Image.BICUBIC)).astype(np.float32)/255
    x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225];x=x.transpose(2,0,1)[None].astype(np.float32)
    y=s.run(None,{inp.name:x})[-1][0,0];y=1/(1+np.exp(-y))
    m=Image.fromarray((np.clip(y,0,1)*255).astype(np.uint8)).resize(im.size,Image.BICUBIC)
    o=im.convert('RGBA');o.putalpha(m);o=o.crop(m.point(lambda v:255 if v>40 else 0).getbbox());o.save(dst)
    bg=Image.new('RGBA',o.size,(244,241,232,255));bg.alpha_composite(o);bg.convert('RGB').resize((o.width*300//o.height,300)).save('chk_'+dst.split('/')[-1].replace('.png','.jpg'))
    print(dst,o.size)
