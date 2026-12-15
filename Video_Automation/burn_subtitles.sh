#!/usr/bin/env bash
# حرق الترجمة على الفيديو بحيث تظهر دائماً (بدون الحاجة لتشغيل ملف SRT منفصل)
#
# الاستخدام:
#   bash Video_Automation/burn_subtitles.sh draft.mp4 subtitles.srt final.mp4
#   bash Video_Automation/burn_subtitles.sh draft.mp4 subtitles.srt final.mp4 "Noto Naskh Arabic"
#
# ملاحظة عن العربية: يجب أن يكون الخط المذكور مثبتاً على جهازك.
# خطوط جيدة ومجانية للعربية: Noto Naskh Arabic و Amiri و Cairo.
#
# يعمل على ويندوز (Git Bash) وماك ولينكس.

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

# مسار الترجمة يمر داخل فلتر -vf، أي كنص عادي لا كوسيط للبرنامج.
# على ويندوز يترجم Git Bash المسارات التي تُمرَّر كوسائط إلى صيغة C:\... تلقائياً،
# لكنه لا يلمس ما بداخل النص، فيصل إلى ffmpeg.exe مساراً بصيغة /c/Users/... لا يعرفه
# وينتج: Unable to open ...subtitles.srt ثم Error opening output files.
# لذلك نحوّل المسار إلى صيغة ويندوز بأنفسنا قبل بناء الفلتر.
SUBS_FILTER_PATH="$SUBS"
if command -v cygpath >/dev/null 2>&1; then
  # -m يعطي مساراً مختلطاً بشرطات مائلة أمامية: C:/Users/me/subtitles.srt
  WIN_PATH=$(cygpath -m "$SUBS")
  case "$WIN_PATH" in
    [A-Za-z]:/*) SUBS_FILTER_PATH="$WIN_PATH" ;;
  esac
elif [ -n "${MSYSTEM:-}" ] || [ "${OSTYPE:-}" != "${OSTYPE#msys}" ]; then
  # احتياط: Git Bash بلا cygpath، نحوّل /c/Users/... يدوياً إلى C:/Users/...
  SUBS_FILTER_PATH=$(printf '%s' "$SUBS" | sed -e 's#^/\([A-Za-z]\)/#\1:/#')
fi

# فلتر subtitles يقرأ المسار كامل حتى علامة الاقتباس التي تحيط به، فلا يمكن تمرير
# مسار يحتوي على ' داخله. نوقف هنا برسالة واضحة أفضل من خطأ FFmpeg الغامض.
case "$SUBS" in
  *"'"*)
    echo "مسار الترجمة يحتوي على علامة اقتباس مفردة ('). انسخ ملف الترجمة إلى مسار بدونها ثم أعد المحاولة."
    exit 1
    ;;
esac

# داخل فلتر FFmpeg: النقطتان تُهربان بـ \ (وإلا انقسم المسار عند حرف القرص في ويندوز)
# والشرطة المائلة العكسية تُضاعف.
ESCAPED_SUBS=${SUBS_FILTER_PATH//\\/\\\\}
ESCAPED_SUBS=${ESCAPED_SUBS//:/\\:}

ffmpeg -y -hide_banner -loglevel warning -i "$VIDEO" \
  -vf "subtitles='${ESCAPED_SUBS}':force_style='FontName=${FONT},FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=60'" \
  -c:v libx264 -crf 20 -preset medium -c:a copy "$OUT"

echo "تم إنشاء الفيديو مع الترجمة: $OUT"
