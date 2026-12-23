"""numbered contact sheet: python sheetn.py DIR OUT COLS W [first last] -> tiles sorted by time, labelled with shot index"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
d, out, cols, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
fs = sorted(os.listdir(d), key=lambda f: float(f[:-4]))
a, b = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, len(fs))
fs = fs[a:b]; im0 = Image.open(f'{d}/{fs[0]}'); h = int(w*im0.height/im0.width); rows = -(-len(fs)//cols)
S = Image.new('RGB', (cols*w, rows*h)); dr = ImageDraw.Draw(S); fnt = ImageFont.truetype('arialbd.ttf', w//6)
for i, f in enumerate(fs):
    x, y = i % cols*w, i//cols*h; S.paste(Image.open(f'{d}/{f}').resize((w, h)), (x, y)); dr.text((x+4, y+2), str(a+i), fill='yellow', font=fnt, stroke_width=3, stroke_fill='black')
S.save(out, quality=85)
