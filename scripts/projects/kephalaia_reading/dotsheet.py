"""Contact sheet of every sublinear dot, to check that each dot is encoded on the letter it stands under.

usage: python dotsheet.py NNN   (run layers.py NNN first)
  -> temp/kephalaia_reading/crops/dots_NNN.png, and one printed row per line whose dot count differs from the reading.

For every text line the sublinear dots are found on the image (small blobs 3-14 px below the measured baseline, detached
from the ink above them) and sorted left to right; the k-th dot is paired with the k-th dotted letter of the reading.
Each tile shows the scan around the dot (3x) with a red tick under the dot centre and the label "line: word / letterN".
A tile whose tick is not under the named letter is a misplaced dot; a pink tile is a dotted letter with no dot found.
The tool only proposes: count mismatches are settled on the pixels (dots joined to a descender, a parenthesis tail or a
dot run of illegible letters are not found or are found in excess). See ledger section 3.56.
"""
import json, sys, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

from model import IMAGES, REPO

p = sys.argv[1].zfill(3)
im = Image.open(IMAGES / f"keph_p{p}.jpg").convert("L")
g = np.array(im).astype(int)
lay_path = REPO / "output/projects/kephalaia_reading/layers/pages" / f"keph_p{p}.json"
if not lay_path.exists():
    sys.exit(f"{lay_path} missing: run layers.py {p} first")
lay = json.load(open(lay_path, encoding="utf-8"))
font = ImageFont.truetype(str(REPO / "scripts/projects/kephalaia_reading/assets/NotoSansCoptic-Regular.ttf"), 22)


def dotted(leiden):
    out, word, chars = [], "", []
    for ch in unicodedata.normalize("NFD", leiden):
        if ch == "̣" and chars:
            chars[-1][1] = True
        elif not unicodedata.combining(ch):
            chars.append([ch, False])
    w, words = [], []
    for c, d in chars:
        if c == " ":
            words.append(w); w = []
        else:
            w.append((c, d))
    words.append(w)
    for w in words:
        txt = "".join(c for c, _ in w)
        for i, (c, d) in enumerate(w):
            if d:
                out.append((txt, i, c))
    return out


tiles = []
for line in lay["lines"]:
    if line.get("type") != "text":
        continue
    y0 = (line["zone"][1] + line["zone"][3]) // 2
    prof = (g[y0 - 30:y0 + 30, 440:1460] < 130).sum(axis=1)
    pk = int(prof.argmax())
    b = pk
    while b + 1 < len(prof) and prof[b + 1] >= 0.25 * prof[pk]:
        b += 1
    base = y0 - 30 + b          # lowest row of the dense x-height band
    y = base - 8                # sublinear dots: centre 4..14 below the baseline
    sub = g[y + 3:y + 24, 440:1460] < 140
    lab, _ = ndimage.label(sub)
    dots = []
    for sl in ndimage.find_objects(lab):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        cy = y + 3 + (sl[0].start + sl[0].stop) / 2
        # a sublinear dot: small, detached from the line above it (top row has no ink right above)
        top = y + 3 + sl[0].start
        cx0, cx1 = 440 + sl[1].start, 440 + sl[1].stop
        if h <= 8 and w <= 8 and h * w >= 9 and base + 3 <= cy <= base + 14 and not (g[top - 1, cx0:cx1] < 140).any():
            dots.append((440 + (sl[1].start + sl[1].stop - 1) / 2, cy))
    dots.sort()
    exp = dotted(line["leiden"])
    if len(dots) != len(exp):
        print(f"l.{line['n']}: {len(exp)} dotted letters in reading, {len(dots)} sublinear dots found "
              f"at {[int(x) for x, _ in dots]}")
    for k in range(max(len(dots), len(exp))):
        lab_txt = f"{line['n']}: " + (f"{exp[k][0]} / {exp[k][2]}{exp[k][1] + 1}" if k < len(exp) else "— (extra dot)")
        if k < len(dots):
            x, cy = dots[k]
            crop = im.crop((int(x) - 34, y - 26, int(x) + 34, y + 22)).resize((204, 144)).convert("RGB")
            d = ImageDraw.Draw(crop)
            tx = 102
            d.line([(tx, 136), (tx, 143)], fill=(220, 0, 0), width=3)
        else:
            crop = Image.new("RGB", (204, 144), (255, 230, 230))
        tile = Image.new("RGB", (204, 176), "white")
        tile.paste(crop, (0, 0))
        ImageDraw.Draw(tile).text((3, 148), lab_txt, fill="black", font=font)
        tiles.append(tile)

cols = 6
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 208, max(1, rows) * 180), "white")
for i, t in enumerate(tiles):
    sheet.paste(t, ((i % cols) * 208, (i // cols) * 180))
out = REPO / "temp/kephalaia_reading/crops" / f"dots_{p}.png"
out.parent.mkdir(parents=True, exist_ok=True)
sheet.save(out)
print(out, len(tiles), "tiles")
