#!/usr/bin/env bash
# تشغيل مراحل المشروع واحدة بعد الأخرى.
#
# الاستخدام:
#   bash projects/<اسم-مشروعك>/run_pipeline.sh
#
# يمكنك تشغيل مرحلة واحدة فقط، انظر التعليقات أدناه.

set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"

AUDIO_DIR="$HERE/audio"
IMAGE_DIR="$HERE/images"
OUT_DIR="$HERE/output"

mkdir -p "$AUDIO_DIR" "$IMAGE_DIR" "$OUT_DIR"

echo "== المشروع: $HERE"

# ---------- 1) النص إلى صوت ----------
if [ -f "$HERE/script.md" ]; then
  echo "-- 1/5 تحويل السكربت إلى صوت..."
  bash "$ROOT/Audio/tts_local.sh" "$HERE/script.md" "$AUDIO_DIR/voice_raw.wav"
else
  echo "-- 1/5 تخطّي: لا يوجد script.md (اكتب سكربتك أولاً)"
fi

# ---------- 2) تنظيف الصوت ----------
if [ -f "$AUDIO_DIR/voice_raw.wav" ]; then
  echo "-- 2/5 تنظيف الصوت..."
  bash "$ROOT/Audio/clean_audio.sh" "$AUDIO_DIR/voice_raw.wav" "$AUDIO_DIR/voice.wav"
else
  echo "-- 2/5 تخطّي: لا يوجد صوت في $AUDIO_DIR"
fi

# ---------- 3) الترجمة من الصوت ----------
if [ -f "$AUDIO_DIR/voice.wav" ]; then
  echo "-- 3/5 توليد الترجمة..."
  python3 "$ROOT/Audio/transcribe.py" "$AUDIO_DIR/voice.wav" -o "$OUT_DIR/subtitles.srt"
else
  echo "-- 3/5 تخطّي: لا يوجد voice.wav"
fi

# ---------- 4) تجميع الفيديو ----------
if [ -f "$AUDIO_DIR/voice.wav" ] && [ -d "$IMAGE_DIR" ] && [ -n "$(ls -A "$IMAGE_DIR" 2>/dev/null)" ]; then
  echo "-- 4/5 تجميع الفيديو..."
  python3 "$ROOT/Video_Automation/build_video.py" "$IMAGE_DIR" "$AUDIO_DIR/voice.wav" "$OUT_DIR/draft.mp4" --vertical
else
  echo "-- 4/5 تخطّي: تحتاج صوتاً وصوراً"
fi

# ---------- 5) حرق الترجمة ----------
if [ -f "$OUT_DIR/draft.mp4" ] && [ -f "$OUT_DIR/subtitles.srt" ]; then
  echo "-- 5/5 إضافة الترجمة على الفيديو..."
  bash "$ROOT/Video_Automation/burn_subtitles.sh" "$OUT_DIR/draft.mp4" "$OUT_DIR/subtitles.srt" "$OUT_DIR/final.mp4"
else
  echo "-- 5/5 تخطّي: تحتاج draft.mp4 و subtitles.srt"
fi

echo "== انتهى. ابحث عن الناتج في: $OUT_DIR"
