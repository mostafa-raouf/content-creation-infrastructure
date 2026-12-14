#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تجميع فيديو من صور + تعليق صوتي باستخدام MoviePy (مجاني، يعمل على جهازك).

الفكرة: يأخذ كل الصور في مجلد، ويقسم مدة الصوت عليها بالتساوي، فتظهر الصور
واحدة بعد الأخرى حتى ينتهي الصوت.

الاستخدام:
    python3 Video_Automation/build_video.py images/ audio/voice.wav output/draft.mp4
    python3 Video_Automation/build_video.py images/ audio/voice.wav output/draft.mp4 --vertical
    python3 Video_Automation/build_video.py images/ audio/voice.wav output/draft.mp4 --seconds-per-image 4

قبل التشغيل مرة واحدة:
    pip install "moviepy>=2.0.0"
    (ويجب أن يكون FFmpeg مثبتاً على الجهاز)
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


def main() -> int:
    parser = argparse.ArgumentParser(description="تجميع فيديو من صور وصوت")
    parser.add_argument("images", help="مجلد الصور")
    parser.add_argument("audio", help="ملف التعليق الصوتي")
    parser.add_argument("output", help="ملف الفيديو الناتج (mp4)")
    parser.add_argument("--vertical", action="store_true", help="مقاس عمودي 1080x1920")
    parser.add_argument("--horizontal", action="store_true", help="مقاس أفقي 1920x1080")
    parser.add_argument("--square", action="store_true", help="مقاس مربع 1080x1080")
    parser.add_argument("--fps", type=int, default=30, help="عدد الإطارات في الثانية (افتراضي 30)")
    parser.add_argument("--seconds-per-image", type=float, default=0,
                        help="مدة كل صورة بالثواني. اتركها 0 ليقسم الصوت عليها بالتساوي")
    args = parser.parse_args()

    images_dir = Path(args.images)
    audio_path = Path(args.audio)
    out_path = Path(args.output)

    if not images_dir.is_dir():
        print(f"لم أجد مجلد الصور: {images_dir}", file=sys.stderr)
        return 1
    if not audio_path.exists():
        print(f"لم أجد ملف الصوت: {audio_path}", file=sys.stderr)
        return 1

    size = SIZES["vertical"]
    if args.horizontal:
        size = SIZES["horizontal"]
    elif args.square:
        size = SIZES["square"]

    images = sorted(p for p in images_dir.iterdir() if p.suffix.lower() in SUPPORTED)
    if not images:
        print(f"لا توجد صور في: {images_dir}", file=sys.stderr)
        return 1

    try:
        from moviepy import AudioFileClip, ImageClip, concatenate_videoclips
    except ImportError:
        print('ثبّت المكتبة أولاً: pip install "moviepy>=2.0.0"', file=sys.stderr)
        return 1

    out_path.parent.mkdir(parents=True, exist_ok=True)

    audio = AudioFileClip(str(audio_path))
    total = audio.duration

    # مدة كل صورة: إما التي طلبها المستخدم، أو قسمة الصوت عليها بالتساوي
    if args.seconds_per_image > 0:
        per_image = args.seconds_per_image
    else:
        per_image = total / len(images)

    clips = [
        ImageClip(str(path)).with_duration(per_image).resized(size)
        for path in images
    ]
    video = concatenate_videoclips(clips, method="chain")

    # نقصّ الفيديو عند نهاية الصوت بالضبط، حتى لا تظهر صورة بلا كلام
    if video.duration > total:
        video = video.subclipped(0, total)
    video = video.with_audio(audio)

    video.write_videofile(
        str(out_path),
        fps=args.fps,
        codec="libx264",
        audio_codec="aac",
        preset="medium",
        threads=4,
    )

    print(f"تم إنشاء الفيديو: {out_path}")
    print(f"عدد الصور: {len(images)} | المدة: {video.duration:.1f} ثانية | المقاس: {size[0]}x{size[1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
