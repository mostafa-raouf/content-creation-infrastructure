# المرحلة الثانية: الصوت

هنا تحوّل النص إلى صوت، وتنظف الصوت، وتحوّل الصوت إلى نص (ترجمة). كل الأدوات مجانية وتعمل على جهازك.

## الأدوات

| الأداة | الرابط | الرخصة | ماذا تفعل لك |
| --- | --- | --- | --- |
| faster-whisper | https://github.com/SYSTRAN/faster-whisper | MIT | يحوّل الكلام إلى نص وملف ترجمة (SRT) بسرعة جيدة، وهو الأسهل للبداية. |
| OpenAI Whisper | https://github.com/openai/whisper | MIT | الأصل الذي بُني عليه كل شيء، دقة عالية ويدعم العربية، لكنه أبطأ. |
| whisper.cpp | https://github.com/ggml-org/whisper.cpp | MIT | نفس الفكرة بصيغة خفيفة تعمل على أجهزة ضعيفة وحتى على الهاتف. |
| Piper | https://github.com/OHF-Voice/piper1-gpl | GPL-3.0 | يحوّل النص إلى كلام طبيعي محلياً، بدون إنترنت وبدون حساب. (المشروع القديم rhasspy/piper متوقف، وهذا خليفته.) |
| Kokoro | https://github.com/hexgrad/kokoro | Apache-2.0 | نموذج صوت صغير يعطي نبرة طبيعية جداً، خفيف وسريع. |
| Demucs | https://github.com/adefossez/demucs | MIT | يفصل الصوت عن الموسيقى، مفيد لتنظيف تسجيل فيه ضجيج خلفي. |
| Pedalboard | https://github.com/spotify/pedalboard | GPL-3.0 | مكتبة تنظيف صوت: إزالة ضجيج، ضبط مستوى، تحسين الوضوح. |
| SFX Kit | https://github.com/wyzowl/sfx-kit | CC0 | مكتبة تضم 320 مؤثراً صوتياً أصلياً للفيديو والرسوم والواجهات. قبل اختيار أي مؤثر، راجع [GUIDE.md](https://github.com/wyzowl/sfx-kit/blob/main/GUIDE.md) و[catalogue.md](https://github.com/wyzowl/sfx-kit/blob/main/catalogue.md) في مستودعها. تُستخدم مع مرحلة الفيديو لمزامنة المؤثرات مع القطع والتعليق الصوتي. |

## الملفات الجاهزة في هذا المجلد

- `transcribe.py`: يحوّل أي ملف صوت أو فيديو إلى ملف ترجمة `SRT` بالعربية.
- `tts_local.sh`: يحوّل ملف نصي إلى ملف صوتي `WAV` بصوت بشري.
- `clean_audio.sh`: ينظف الصوت (ضجيج، مستوى، وضوح) بأمر واحد.

## خطوات العمل

1. حمّل صوتاً (Voice) مرة واحدة:

```bash
python3 -m piper_tts.download_voices
```

سيطبع لك قائمة الأصوات المتاحة. اختر صوتاً عربياً (مثال يبدأ بـ `ar_`) ثم:

```bash
python3 -m piper_tts.download_voices ar_JO-kareem-medium
```

2. حوّل السكربت إلى صوت:

```bash
bash Audio/tts_local.sh projects/اول-فيديو/script.md projects/اول-فيديو/audio/voice_raw.wav ar_JO-kareem-medium
```

3. نظّف الصوت:

```bash
bash Audio/clean_audio.sh projects/اول-فيديو/audio/voice_raw.wav projects/اول-فيديو/audio/voice.wav
```

4. استخرج الترجمة من الصوت:

```bash
python3 Audio/transcribe.py projects/اول-فيديو/audio/voice.wav -o projects/اول-فيديو/output/subtitles.srt
```

## ملاحظات

- أول تشغيل لأي نموذج يقوم بتحميله مرة واحدة فقط، بعدها يعمل بدون إنترنت.
- الترجمة العربية تحتاج مراجعة بشرية دائماً، خصوصاً الأسماء والأرقام.
- الصوت النظيف أهم من الصوت الغالي: سجّل في غرفة هادئة، وشغّل `clean_audio.sh` بعدها.
