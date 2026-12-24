# build/grid_preview.jpg: the painting at 1800 px with a labelled 10% grid, for planning crop boxes in %.
import json, os, sys
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
R = os.path.abspath(sys.argv[1]); E = json.load(open(f'{R}/episode.json'))
im = Image.open(os.path.join(R, E['painting'])); im.draft('RGB', (2400, 2400)); im = im.convert('RGB')
im = im.resize((1800, round(1800 * im.height / im.width))); d = ImageDraw.Draw(im); W, H = im.size
for i in range(1, 10):
    x = i * W / 10; y = i * H / 10
    d.line([(x, 0), (x, H)], fill=(255, 255, 0), width=1); d.text((x + 3, 3), str(i * 10), fill=(255, 255, 0))
    d.line([(0, y), (W, y)], fill=(255, 255, 0), width=1); d.text((3, y + 3), str(i * 10), fill=(255, 255, 0))
os.makedirs(f'{R}/build', exist_ok=True); im.save(f'{R}/build/grid_preview.jpg', quality=85)
print('grid ->', f'{R}/build/grid_preview.jpg', f'(painting {E["painting"]})')
