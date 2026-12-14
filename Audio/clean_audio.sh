#!/usr/bin/env bash
# تنظيف الصوت بأمر واحد باستخدام FFmpeg (مجاني ومفتوح المصدر)
#
# الاستخدام:
#   bash Audio/clean_audio.sh voice_raw.wav voice_clean.wav
#
# ما الذي يفعله؟
#   1. highpass=f=80        يحذف الهدير المنخفض (مروحة، مكيف، اهتزاز الميكروفون)
#   2. afftdn=nf=-25        يقلل الضجيج الخلفي الثابت
#   3. loudnorm=I=-16       يضبط مستوى الصوت ليكون واضحاً ومتوازناً
#   4. -ar 48000            يجعل تردد الصوت 48 كيلوهرتز، مناسب للفيديو

set -euo pipefail

IN="${1:?الاستخدام: bash Audio/clean_audio.sh <ملف-الدخل> [ملف-الخرج]}"
OUT="${2:-${IN%.*}_clean.wav}"

if [ ! -f "$IN" ]; then
  echo "لم أجد الملف: $IN"
  exit 1
fi

ffmpeg -y -hide_banner -loglevel warning -i "$IN" \
  -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 48000 "$OUT"

echo "تم إنشاء الصوت النظيف: $OUT"
