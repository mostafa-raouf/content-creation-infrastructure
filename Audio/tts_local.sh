#!/usr/bin/env bash
# تحويل ملف نصي إلى صوت بشري باستخدام Piper (مجاني، محلي، بدون إنترنت بعد التحميل الأول)
#
# الاستخدام:
#   bash Audio/tts_local.sh script.md out.wav
#   bash Audio/tts_local.sh script.md out.wav ar_JO-kareem-medium
#
# قبل أول استخدام:
#   pip install piper-tts
#   python3 -m piper_tts.download_voices              # يعرض الأصوات المتاحة
#   python3 -m piper_tts.download_voices <اسم-الصوت>  # يحمّل الصوت مرة واحدة

set -euo pipefail

TEXT_FILE="${1:-text.txt}"
OUT_FILE="${2:-voice.wav}"
VOICE="${3:-ar_JO-kareem-medium}"

if [ ! -f "$TEXT_FILE" ]; then
  echo "لم أجد ملف النص: $TEXT_FILE"
  echo "الاستخدام: bash Audio/tts_local.sh <ملف-النص> <ملف-الصوت-الناتج> [اسم-الصوت]"
  exit 1
fi

mkdir -p "$(dirname "$OUT_FILE")"

# --input-file يقرأ النص من الملف، و -f يكتب الناتج في ملف واحد
python3 -m piper_tts -m "$VOICE" --input-file "$TEXT_FILE" -f "$OUT_FILE"

echo "تم إنشاء الصوت: $OUT_FILE"
echo "الخطوة التالية: bash Audio/clean_audio.sh \"$OUT_FILE\""
