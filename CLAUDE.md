# Project: LogicCoreLab YouTube Shorts

Before making or changing any video, read `shorts/PLAYBOOK.md` and follow its retention rules, house style and
credit-reporting rule. Shared rendering code is in `shorts/engine.py`; music synthesis is in `music/synthlib.py`.
Each short lives in `shorts/<name>/` with `video.py` (scenes), `score.py` (music + sfx), `cover.py` (thumbnails)
and `audio/` (narration clips). Render outputs go to `shorts/<name>/out/` (git-ignored).
