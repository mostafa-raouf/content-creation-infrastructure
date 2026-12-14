#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
توحيد مقاسات كل الصور في مجلد، بدون تشويه، مع تعبئة الفراغ بلون واحد.

الاستخدام:
    python3 Visuals/batch_resize.py images/ --vertical      # 1080x1920 (ريلز/تيك توك)
    python3 Visuals/batch_resize.py images/ --horizontal    # 1920x1080 (يوتيوب)
    python3 Visuals/batch_resize.py images/ --vertical -o images/fixed

قبل التشغيل مرة واحدة:
    pip install pillow
"""

import argparse
import sys
from pathlib import Path

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
SIZES = {
    "vertical": (1080, 1920),
    "horizontal": (1920, 1080),
    "square": (1080, 1080),
}


def fit(image, size, background=(0, 0, 0)):
    """يضع الصورة داخل المقاس المطلوب مع الحفاظ على نسبها، ويملأ الباقي بالخلفية."""
    from PIL import Image

    canvas = Image.new("RGB", size, background)
    copy = image.convert("RGB").copy()
    copy.thumbnail(size, Image.LANCZOS)
    offset = ((size[0] - copy.width) // 2, (size[1] - copy.height) // 2)
    canvas.paste(copy, offset)
    return canvas


def main() -> int:
    parser = argparse.ArgumentParser(description="توحيد مقاسات الصور")
    parser.add_argument("folder", help="مجلد الصور")
    parser.add_argument("-o", "--output", help="مجلد الناتج (افتراضياً images/fixed)")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--vertical", action="store_true", help="1080x1920")
    group.add_argument("--horizontal", action="store_true", help="1920x1080")
    group.add_argument("--square", action="store_true", help="1080x1080")
    args = parser.parse_args()

    size = SIZES["vertical"]
    if args.horizontal:
        size = SIZES["horizontal"]
    elif args.square:
        size = SIZES["square"]

    source = Path(args.folder)
    if not source.is_dir():
        print(f"لم أجد المجلد: {source}", file=sys.stderr)
        return 1

    target = Path(args.output) if args.output else source / "fixed"
    target.mkdir(parents=True, exist_ok=True)

    try:
        from PIL import Image
    except ImportError:
        print("ثبّت المكتبة أولاً: pip install pillow", file=sys.stderr)
        return 1

    images = sorted(p for p in source.iterdir() if p.suffix.lower() in SUPPORTED)
    done = 0
    for path in images:
        try:
            with Image.open(path) as img:
                fit(img, size).save(target / (path.stem + ".jpg"), quality=92)
            done += 1
        except Exception as error:  # noqa: BLE001
            print(f"فشل: {path.name} ({error})", file=sys.stderr)

    print(f"انتهى: {done} من {len(images)} صورة بمقاس {size[0]}x{size[1]}. الناتج في: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
