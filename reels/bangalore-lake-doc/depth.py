import sys,torch
from transformers import pipeline
from PIL import Image
torch.set_num_threads(2)
p=pipeline('depth-estimation',model='depth-anything/Depth-Anything-V2-Small-hf',device='cpu')
for f in sys.argv[1:]:
    im=Image.open('../blr/im/'+f+'.jpg').convert('RGB')
    d=p(im)['depth'].resize(im.size)
    d.save('dep/'+f+'.png');print(f,flush=True)
