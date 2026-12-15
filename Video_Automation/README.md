# المرحلة الرابعة: تجميع الفيديو

هنا تركب الصوت والصور والترجمة وتخرج الفيديو النهائي. كل الأدوات مجانية وتعمل على جهازك.

## الأدوات

| الأداة | الرابط | الرخصة | ماذا تفعل لك |
| --- | --- | --- | --- |
| FFmpeg | https://github.com/FFmpeg/FFmpeg | LGPL-2.1 أو GPL-2.0 حسب المكوّنات (من عائلة GPL) | الأداة الأساسية لكل شيء في الصوت والفيديو: قص، دمج، ضغط، وحرق الترجمة. |
| MoviePy | https://github.com/Zulko/moviepy | MIT | تركيب الفيديو بالبايثون: صور + صوت + مقاطع، بسطور قليلة. |
| ffmpeg-python | https://github.com/kkroening/ffmpeg-python | Apache-2.0 | يكتب أوامر FFmpeg من داخل بايثون عندما تحتاج تحكماً أدق. |
| LosslessCut | https://github.com/mifi/lossless-cut | GPL-2.0 | برنامج بسيط للقص السريع بدون إعادة ترميز، لتنظيف المقاطع قبل التجميع. |
| GPT-code-video-skills | https://github.com/zhenbai123/GPT-code-video-skills | MIT | حزمة تضم 662 مهارة مفتوحة للفيديو بالكود. تساعدك تختار الطريقة المناسبة لطلبك، أو تفكك فيديو مرجعياً إلى مشاهد وprompts. `query_skills.py` للبحث، و`reverse_video_probe.py` لتفكيك المرجع. |

## الملفات الجاهزة في هذا المجلد

- `build_video.py`: يجمع الصور مع التعليق الصوتي ويخرج فيديو MP4.
- `burn_subtitles.sh`: يحرق ملف الترجمة على الفيديو بحيث تظهر دائماً.

## خطوات العمل

1. ضع الصور في `projects/<اسم-مشروعك>/images/` (بالمقاس الصحيح، الأفضل 1080x1920 أو 1920x1080).
2. ضع الصوت في `projects/<اسم-مشروعك>/audio/voice.wav`.
3. اجمع الفيديو:

```bash
python3 Video_Automation/build_video.py projects/اول-فيديو/images projects/اول-فيديو/audio/voice.wav projects/اول-فيديو/output/draft.mp4 --vertical
```

4. اخرج الترجمة من الصوت إن لم تكن موجودة:

```bash
python3 Audio/transcribe.py projects/اول-فيديو/audio/voice.wav -o projects/اول-فيديو/output/subtitles.srt
```

5. احرق الترجمة على الفيديو:

```bash
bash Video_Automation/burn_subtitles.sh projects/اول-فيديو/output/draft.mp4 projects/اول-فيديو/output/subtitles.srt projects/اول-فيديو/output/final.mp4
```

## ملاحظات

- FFmpeg يجب أن يكون مثبتاً على جهازك. على ويندوز: نزّله من ffmpeg.org وأضفه إلى PATH. على ماك: `brew install ffmpeg`. على لينكس: `sudo apt install ffmpeg`.
- الترجمة العربية تحتاج خطاً يدعم العربية (مثل Noto Naskh Arabic أو Amiri). ملف `burn_subtitles.sh` يشرح كيف تختار الخط.
- الفيديو النهائي كبير الحجم عادة، لذلك لا يُرفع إلى GitHub.
