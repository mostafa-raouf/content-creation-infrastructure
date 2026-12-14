#!/usr/bin/env bash
# حرق الترجمة على الفيديو بحيث تظهر دائماً (بدون الحاجة لتشغيل ملف SRT منفصل)
#
# الاستخدام:
#   bash Video_Automation/burn_subtitles.sh draft.mp4 subtitles.srt final.mp4
#   bash Video_Automation/burn_subtitles.sh draft.mp4 subtitles.srt final.mp4 "Noto Naskh Arabic"
#
# ملاحظة عن العربية: يجب أن يكون الخط المذكور مثبتاً على جهازك.
# خطوط جيدة ومجانية للعربية: Noto Naskh Arabic و Amiri و Cairo.

set -euo pipefail

VIDEO="${1:?الاستخدام: bash burn_subtitles.sh <فيديو> <ملف-الترجمة> [ملف-الخرج] [اسم-الخط]}"
SUBS="${2:?الاستخدام: bash burn_subtitles.sh <فيديو> <ملف-الترجمة> [ملف-الخرج] [اسم-الخط]}"
OUT="${3:-${VIDEO%.*}_subtitled.mp4}"
FONT="${4:-Noto Naskh Arabic}"

for f in "$VIDEO" "$SUBS"; do
  if [ ! -f "$f" ]; then
    echo "لم أجد الملف: $f"
    exit 1
  fi
done

# في FFmpeg داخل الفلاتر، النقطتان والفواصل يجب أن تُهرب بـ \
ESCAPED_SUBS=$(printf '%s' "$SUBS" | sed -e 's/:/\\\\:/g' -e "s/'/\\\\'/g")

ffmpeg -y -hide_banner -loglevel warning -i "$VIDEO" \
  -vf "subtitles='${ESCAPED_SUBS}':force_style='FontName=${FONT},FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=60'" \
  -c:v libx264 -crf 20 -preset medium -c:a copy "$OUT"

echo "تم إنشاء الفيديو مع الترجمة: $OUT"
