# Видеоуроки «Невидимая половина Claude» (docs/claude/claude-16/video)

Слайды 720×900 в стиле приложения + русская озвучка (Piper, голос ru_RU-irina-medium) + субтитры.

    pip install piper-tts numpy          # Playwright и ffmpeg уже есть в облачной среде
    curl -LO https://huggingface.co/rhasspy/piper-voices/resolve/main/ru/ru_RU/irina/medium/ru_RU-irina-medium.onnx
    curl -LO https://huggingface.co/rhasspy/piper-voices/resolve/main/ru/ru_RU/irina/medium/ru_RU-irina-medium.onnx.json
    python3 -I scripts.py                 # сценарии → json/<ch>.json
    PIPER_MODEL=./ru_RU-irina-medium.onnx python3 -I build.py json/ch-17.json out/ch-17

Результат: out/ch-17/ch-17.mp4 и постер ch-17.jpg. Если видео главы заменяется, файл получает новое имя
(ch-04.v2.mp4) и запись в D.vver в index.html — иначе у пользователей останется старое видео из офлайн-кэша.
Субтитры пишутся как есть; произношение английских названий для озвучки — таблица PRON в build.py.

## Версия 3 (12.12.2026): 17 глав, порядок по рекомендации
Сценарии: scripts_v3_A.py … scripts_v3_D.py (пишут json3/<id>.json, total=17), затем
`PIPER_MODEL=… python3 -I build.py json3/<id>.json out3/<id>` и копия в docs/claude/claude-16/video/<id>.v3.mp4/.jpg.
