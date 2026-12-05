#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
# Downloads the Pexels originals listed in photos.py (if missing) into photos-src/
# and writes 400, 600, 1000 and 1600 px wide WebP files into img/.
# Run from the repo root: python3 tools/build_images.py
import os, sys, urllib.request
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photos import PHOTOS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "photos-src"); OUT = os.path.join(ROOT, "img")
os.makedirs(SRC, exist_ok=True); os.makedirs(OUT, exist_ok=True)
for name, (pid, _, _) in PHOTOS.items():
    src = os.path.join(SRC, f"{pid}.jpg")
    if not os.path.exists(src):
        url = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=2000"
        urllib.request.urlretrieve(url, src)
    im = Image.open(src).convert("RGB")
    for w in (400, 600, 1000, 1600):
        out = os.path.join(OUT, f"{name}-{w}.webp")
        if os.path.exists(out):
            continue
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(out, "WEBP", quality=72, method=6)
print("images ok")
