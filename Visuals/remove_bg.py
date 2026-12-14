#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
إزالة خلفية كل الصور في مجلد باستخدام rembg (مجاني، يعمل على جهازك).

الاستخدام:
    python3 Visuals/remove_bg.py images/
    python3 Visuals/remove_bg.py images/ -o images/no-bg

قبل التشغيل مرة واحدة:
    pip install rembg pillow
"""

import argparse
import sys
from pathlib import Path

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def main() -> int:
    parser = argparse.ArgumentParser(description="إزالة خلفية الصور في مجلد")
    parser.add_argument("folder", help="مجلد الصور الأصلية")
    parser.add_argument("-o", "--output", help="مجلد الناتج (افتراضياً بجانب الأصل)")
    args = parser.parse_args()

    source = Path(args.folder)
    if not source.is_dir():
        print(f"لم أجد المجلد: {source}", file=sys.stderr)
        return 1

    target = Path(args.output) if args.output else source / "no-bg"
    target.mkdir(parents=True, exist_ok=True)

    try:
        from rembg import remove
        from PIL import Image
    except ImportError:
        print("ثبّت المكتبات أولاً: pip install rembg pillow", file=sys.stderr)
        return 1

    images = sorted(p for p in source.iterdir() if p.suffix.lower() in SUPPORTED)
    if not images:
        print(f"لا توجد صور في: {source}")
        return 0

    done = 0
    for path in images:
        try:
            with Image.open(path) as img:
                result = remove(img.convert("RGBA"))
            out_path = target / (path.stem + ".png")
            result.save(out_path)
            done += 1
            print(f"تم: {path.name} -> {out_path.name}")
        except Exception as error:  # noqa: BLE001
            print(f"فشل: {path.name} ({error})", file=sys.stderr)

    print(f"\nانتهى: {done} من {len(images)} صورة. الناتج في: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
