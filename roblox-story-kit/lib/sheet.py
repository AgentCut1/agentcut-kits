"""python sheet.py <folder> <out.jpg> [cols] [cell width]: contact sheet of every jpg in a folder"""
import sys, glob
from PIL import Image
d, out = sys.argv[1:3]; c = int(sys.argv[3]) if len(sys.argv) > 3 else 8; w = int(sys.argv[4]) if len(sys.argv) > 4 else 250
f = sorted(glob.glob(d+'/*.jpg')+glob.glob(d+'/*.png')); h = w*16//9; S = Image.new('RGB', (w*c, h*-(-len(f)//c)))
for i, p in enumerate(f): S.paste(Image.open(p).resize((w, h)), (i % c*w, i//c*h))
S.save(out)
