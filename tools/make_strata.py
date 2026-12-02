"""Crop the photos used for the rock-column layers (home page and case finder).

Each layer shows a real trace from its own case, cropped from an image the site
already hosts. Writes assets/img/strata/<layer>.jpg. Run after the image Action
has copied the source images, then run build.py.
"""
from pathlib import Path
from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
OUT = IMG / "strata"
W = 640  # output width in px (about 3x the column's photo width)

# layer class: (source image, crop box as fractions x0, y0, x1, y1)
CROPS = {
    "today":     ("remote/usgs-grand-canyon-rocks-0.jpg", (0.00, 0.28, 0.62, 0.60)),
    "cascadia":  ("remote/usgs-sediment-core-with-tsunami-deposit-detail-annotated.jpg", (0.37, 0.27, 0.77, 0.55)),
    "scablands": ("scablands-lower-grand-coulee.jpg", (0.79, 0.24, 1.00, 0.50)),
    "lion":      ("remote/wiki-thylacoleo-skeleton-naracoorte.jpg", (0.50, 0.40, 0.90, 0.68)),
    "crater":    ("remote/usgs-rdj00001-cp.jpg", (0.24, 0.63, 0.66, 0.85)),
    "whales":    ("remote/wiki-eocetus-wardii-innominate-usnm-310633.jpg", (0.12, 0.08, 0.72, 0.42)),
    "dinos":     ("remote/fhwa-82357-f1a-k-pg-boundary-with-hand-for-scale.jpg", (0.00, 0.06, 1.00, 0.60)),
    "mito":      ("remote/wiki-mitochondria-mammalian-lung-tem.jpg", (0.00, 0.00, 1.00, 0.93)),
    "earth":     ("remote/wiki-gisp2-ice-core-1837m.jpg", (0.25, 0.07, 0.62, 0.93)),
    "cosmos":    ("wmap-9yr-microwave-sky.jpg", (0.30, 0.25, 0.70, 0.75)),
}


def main():
    OUT.mkdir(exist_ok=True)
    for name, (src, (x0, y0, x1, y1)) in CROPS.items():
        im = Image.open(IMG / src).convert("RGB")
        w, h = im.size
        im = im.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)))
        if im.width != W:
            im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
        # A light, shared treatment so photos from different sources read as one column.
        im = ImageEnhance.Color(im).enhance(0.6 if name == "cosmos" else 0.85)
        im.save(OUT / f"{name}.jpg", quality=80, optimize=True, progressive=True)
        print(name, im.size, (OUT / f"{name}.jpg").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
