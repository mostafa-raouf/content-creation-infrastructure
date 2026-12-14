#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تحويل صوت أو فيديو إلى ملف ترجمة SRT باستخدام faster-whisper (مجاني، يعمل على جهازك).

الاستخدام:
    python3 Audio/transcribe.py صوتي.wav
    python3 Audio/transcribe.py صوتي.wav -o output/subtitles.srt
    python3 Audio/transcribe.py صوتي.wav -m medium        # دقة أعلى، أبطأ
    python3 Audio/transcribe.py صوتي.mp4 -l ar             # العربية (الافتراضي)

قبل التشغيل مرة واحدة:
    pip install faster-whisper
"""

import argparse
import sys
from pathlib import Path


def srt_time(seconds: float) -> str:
    """يحوّل الثواني إلى صيغة الوقت التي يفهمها ملف SRT: 00:01:23,456"""
    if seconds < 0:
        seconds = 0
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis == 1000:  # تصحيح التقريب
        millis = 999
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def main() -> int:
    parser = argparse.ArgumentParser(description="توليد ملف ترجمة SRT من ملف صوت أو فيديو")
    parser.add_argument("input", help="مسار ملف الصوت أو الفيديو")
    parser.add_argument("-o", "--output", help="مسار ملف SRT الناتج (افتراضياً بجانب الملف الأصلي)")
    parser.add_argument("-m", "--model", default="small",
                        help="حجم النموذج: tiny, base, small, medium, large-v3 (الافتراضي small)")
    parser.add_argument("-l", "--language", default="ar", help="لغة الكلام (الافتراضي ar)")
    parser.add_argument("--device", default="auto", help="auto أو cpu أو cuda")
    args = parser.parse_args()

    source = Path(args.input)
    if not source.exists():
        print(f"لم أجد الملف: {source}", file=sys.stderr)
        return 1

    output = Path(args.output) if args.output else source.with_suffix(".srt")
    output.parent.mkdir(parents=True, exist_ok=True)

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("مكتبة faster-whisper غير مثبتة. شغّل: pip install faster-whisper", file=sys.stderr)
        return 1

    # int8 أخف وأسرع على المعالجات العادية، وبدون كرت شاشة
    model = WhisperModel(args.model, device=args.device, compute_type="int8")

    segments, info = model.transcribe(
        str(source),
        language=args.language,
        vad_filter=True,      # يتجاهل الصمت الطويل
        beam_size=5,
    )

    count = 0
    with output.open("w", encoding="utf-8") as handle:
        for index, segment in enumerate(segments, start=1):
            text = segment.text.strip()
            if not text:
                continue
            handle.write(f"{index}\n")
            handle.write(f"{srt_time(segment.start)} --> {srt_time(segment.end)}\n")
            handle.write(f"{text}\n\n")
            count += 1

    print(f"تم إنشاء {count} سطر ترجمة في: {output}")
    print(f"اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.0%})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
