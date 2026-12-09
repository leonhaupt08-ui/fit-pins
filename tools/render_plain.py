# Plain photo pins (no text): python3 tools/render_plain.py [slug]
# product layout -> photo contained on light background; other -> photo cover-cropped to 2:3.
import json, os, sys, io, subprocess
from PIL import Image
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
q = json.load(open(os.path.join(root, 'queue.json')))
W, H = 1000, 1500
for e in q:
    if e['status'] != 'queued' or e.get('style') != 'plain' or (len(sys.argv) > 1 and e['slug'] != sys.argv[1]):
        continue
    out = os.path.join(root, 'pins', e['slug'] + '.jpg')
    if os.path.exists(out) and len(sys.argv) == 1:
        continue
    data = subprocess.run(['curl', '-sSfL', e['source_image']], capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(data)).convert('RGB')
    if e.get('layout') == 'product':
        bg = Image.new('RGB', (W, H), (255, 255, 255))
        s = min((W - 120) / im.width, (H - 160) / im.height)
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        bg.paste(im, ((W - im.width) // 2, (H - im.height) // 2)); im = bg
    else:
        s = max(W / im.width, H / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        y = 0.3 if '30%' in e.get('position', '') else 0.5
        x0 = (im.width - W) // 2; y0 = int((im.height - H) * y)
        im = im.crop((x0, y0, x0 + W, y0 + H))
    im.save(out, quality=90)
    print('plain', e['slug'])
