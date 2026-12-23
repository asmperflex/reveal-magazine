#!/usr/bin/env python3
"""Photos for imported pieces: look at them, then make them belong to the page (owner's rule: no boxed photos).

  photo.py sheet N                              all photos of draft N on one numbered sheet, with their sizes
  photo.py zoom N K X1,Y1,X2,Y2                 a corner enlarged: read the nameplate, find the edge of a printed frame
  photo.py cut N K NAME [--crop X1,Y1,X2,Y2] [--poly "x,y x,y ..."] [--no-below Y]
                                                product cut from its background            -> cut-NAME.webp
  photo.py fade N K NAME [--crop ...]           photo kept whole, its edges dissolve       -> fade-NAME.webp
  photo.py melt N K NAME [--crop ...]           light ground made white, melts into paper  -> melt-NAME.webp

N is the draft number, K the photo's number on the sheet. --crop is in pixels of the original photo. --poly (an outline
drawn by hand, filled solid) and --no-below (cuts a floor reflection) are in pixels of the result of the first cut.
Every command writes a JPG preview to .import/preview/ on the colour of the page. Look at it before using the photo.
Needs: pip install numpy pillow onnxruntime. The cutting model (179 MB) is downloaded once.
"""
import argparse, os, sys, urllib.request
from common import PHOTOS, WORK, draft

MODEL_URL = 'https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx'
MODEL_SIZE = 178648008
PAPER = (244, 239, 230)
WIDEST = 1500


def model():
    path = os.environ.get('REVEAL_CUT_MODEL') or os.path.join(os.path.expanduser('~'), '.cache', 'reveal', 'isnet-general-use.onnx')
    if not os.path.exists(path) or os.path.getsize(path) != MODEL_SIZE:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        print('downloading the cutting model, 179 MB, once ...', flush=True)
        urllib.request.urlretrieve(MODEL_URL, path + '.part')
        if os.path.getsize(path + '.part') != MODEL_SIZE: sys.exit('the model did not download whole; run the command again')
        os.replace(path + '.part', path)
    return path


def mask(im):
    import numpy as np, onnxruntime as ort
    from PIL import Image
    a = np.asarray(im.resize((1024, 1024), Image.LANCZOS), np.float32)
    a = a / max(a.max(), 1e-6) - .5
    s = ort.InferenceSession(model(), providers=['CPUExecutionProvider'])
    m = s.run(None, {s.get_inputs()[0].name: a.transpose(2, 0, 1)[None]})[0][0, 0]
    m = (m - m.min()) / max(m.max() - m.min(), 1e-6)
    return Image.fromarray((m * 255).astype('uint8')).resize(im.size, Image.LANCZOS)


def outline(size, points):
    from PIL import Image, ImageDraw
    m = Image.new('L', (size[0] * 3, size[1] * 3), 0)
    ImageDraw.Draw(m).polygon([(x * 3, y * 3) for x, y in points], fill=255)
    return m.resize(size, Image.LANCZOS)


def box(alpha): return alpha.point(lambda v: 255 * (v > 20)).getbbox()


def cut(im, points, floor):
    import numpy as np
    m = mask(im)
    if not box(m): sys.exit('the model found no product here: use fade')
    im = im.convert('RGBA'); im.putalpha(m); im = im.crop(box(m))
    if points: im.putalpha(outline(im.size, points))
    if floor: im.paste((0, 0, 0, 0), (0, floor, im.width, im.height))
    if not box(im.getchannel('A')): sys.exit('nothing left after --poly / --no-below')
    # A flat dark or grey face often comes out half transparent, and then the page shows through the product.
    a = np.asarray(im.getchannel('A')); h, w = a.shape
    core = a[h // 5:h * 4 // 5, w // 5:w * 4 // 5]
    soft = float(((core > 25) & (core < 230)).mean())
    if soft > .06: print(f'WARNING: {soft:.0%} of the middle is half transparent. Draw its outline with --poly, or use fade.')
    return im


def melt(im):
    import numpy as np
    from PIL import Image, ImageFilter
    small = im.resize((160, max(1, round(160 * im.height / im.width))))
    ground = small.filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(14)).resize(im.size)
    v, g = np.asarray(im, np.float32), np.asarray(ground, np.float32)
    if g.mean() < 170: print('WARNING: the ground of this photo is not light; melt will look dirty. Use fade or cut.')
    return Image.fromarray(np.clip(v / np.maximum(g * .97, 1) * 255, 0, 255).astype('uint8'))


def preview(im, name):
    from PIL import Image
    if im.mode == 'RGBA':
        page = Image.new('RGBA', im.size, PAPER + (255,)); page.alpha_composite(im); im = page
    im = im.convert('RGB'); im.thumbnail((1400, 1400))
    os.makedirs(os.path.join(WORK, 'preview'), exist_ok=True)
    out = os.path.join(WORK, 'preview', name + '.jpg'); im.save(out, quality=88)
    print('look at', os.path.relpath(out))


def numbers(text): return tuple(int(float(v)) for v in text.split(','))


def main():
    from PIL import Image, ImageDraw
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('what', choices=['sheet', 'zoom', 'cut', 'fade', 'melt'])
    ap.add_argument('n', type=int); ap.add_argument('rest', nargs='*')
    ap.add_argument('--crop', type=numbers); ap.add_argument('--no-below', type=int)
    ap.add_argument('--poly', type=lambda t: [numbers(p) for p in t.split()])
    a = ap.parse_args()
    files = draft(a.n)[2]
    if not files: sys.exit(f'draft {a.n} has no photos')
    if a.what == 'sheet':
        tiles = []
        for i, f in enumerate(files, 1):
            im = Image.open(f).convert('RGB'); label = f'{i}: {os.path.basename(f)}, {im.width} x {im.height}'; print(label)
            im.thumbnail((760, 760)); t = Image.new('RGB', (780, im.height + 34), 'white'); t.paste(im, (10, 28))
            ImageDraw.Draw(t).text((10, 8), label, fill='black'); tiles.append(t)
        rows = [tiles[i:i + 2] for i in range(0, len(tiles), 2)]
        page = Image.new('RGB', (1560, sum(max(t.height for t in r) for r in rows)), 'white'); y = 0
        for r in rows:
            for k, t in enumerate(r): page.paste(t, (780 * k, y))
            y += max(t.height for t in r)
        return preview(page, f'{a.n}-sheet')
    if len(a.rest) != 2: ap.error(f'{a.what} needs N, K and ' + ('a box' if a.what == 'zoom' else 'a name'))
    k = int(a.rest[0])
    if not 1 <= k <= len(files): sys.exit(f'draft {a.n} has photos 1 to {len(files)}')
    im = Image.open(files[k - 1]).convert('RGB')
    if a.what == 'zoom':
        im = im.crop(numbers(a.rest[1])); s = max(1, 1300 / im.width)
        return preview(im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS), f'{a.n}-{k}-zoom')
    name = a.rest[1]
    if not all(c.isdigit() or c == '-' or 'a' <= c <= 'z' for c in name): sys.exit('name: lower-case letters, digits and hyphens only')
    if a.crop: im = im.crop(a.crop)
    if a.what == 'cut': im = cut(im, a.poly, a.no_below); print('size for --poly / --no-below:', im.size); im = im.crop(box(im.getchannel('A')))
    if a.what == 'melt': im = melt(im)
    if im.width > WIDEST: im = im.resize((WIDEST, round(im.height * WIDEST / im.width)), Image.LANCZOS)
    if im.width < 700: print(f'WARNING: only {im.width} px wide; fine inside the text, small for the main photo')
    out = os.path.join(PHOTOS, f'{a.what}-{name}.webp'); im.save(out, quality=86, method=6)
    print('wrote', os.path.relpath(out), im.size); preview(im, f'{a.what}-{name}')


if __name__ == '__main__': main()
