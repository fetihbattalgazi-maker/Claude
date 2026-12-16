# LogicCoreLab Shorts Playbook

What viewers watch and how every LogicCoreLab short should be built. Researched 2026-11-29 from third-party
studies and creator guides (not YouTube's own data), so treat numbers as heuristics and check YouTube Studio.

## What people watch on Shorts (2026)
- By share of views, **Entertainment** leads (~17% in a TubeBuddy 90-day sample): pranks, challenges, "oddly satisfying".
- By average views per video, **Food & Drink** (~989k) and **Home/DIY** (~921k) lead (Tubular Labs).
- Most engaging content types: **humor** (48%), entertainment (39%), **pets** (27%), food (24%).
- Rising formats: day-in-the-life, POV storytelling, **AI-voiceover stories**, DIY how-tos.

**For a science/explainer channel this means:** tie every topic to everyday life, animals, food, money or the
body; open with a surprising claim or question; use "satisfying" motion (filling bars, counters, reveals).

## Retention rules (apply to every video)
1. **Hook on the first frame.** The title or hook text must already be on screen at 0.0s, without waiting for a
   pop-in. Most drop-off happens in the first 3 seconds. No logo or intro before the hook.
2. **The first spoken line is the hook:** a surprising number, a question, or a "this just happened".
3. **Length 30–45 s** for explainers. Cut anything that is not setup or payoff.
4. **One clear payoff** (the "aha" number or reveal) at about 60–75% of the runtime.
5. **Captions always.** Many viewers watch muted, so keep the big animated subtitles.
6. **Loopable ending.** Keep the outro short (~2 s). End on a line or visual that flows back into the opening.
7. **Visual change every 2–3 s**: new element, counter or transition.

## Language / audience (open decision for the owner)
The current format pairs English narration with Turkish subtitles, which serves neither audience fully:
- Turkish audience: Turkish narration + Turkish subtitles.
- Global audience: English narration + English subtitles (higher RPM, larger reach).
- Best of both: render two versions per video (extra narration costs ~2–3 Higgsfield credits).

## Titles, hashtags, covers
- Title ≤ 60 characters before hashtags, built on curiosity or a number: "X just happened… here's why".
- 3–5 hashtags: 1–2 topical (#Nvidia, #Mars), 1–2 category (#science, #space), plus #Shorts.
- Cover: 3–5 huge words, one big icon, one contrasting number badge. Readable at phone-thumbnail size.

## Brand: logo and end card
- Channel logo: `shorts/assets/logo_original.png` (owner's original). Transparent cut-outs made from it:
  `logo.png` (full), `logo_mark.png` (brain + flask symbol), `logo_word.png` ("logiccorelab" wordmark).
  Use them through `engine.logo(fr, 'mark'|'word'|'', cx, cy, width)`. Do not redraw or recolor the logo.
- Watermark (top of every scene) = logo mark + wordmark, via `watermark(d, fr)`.
- Every video ends with the animated end card (v3, owner's reference 2026-11-29: the classic "subscribe bar" held up
  in creator thumbnails, without a person): `make_frame(..., cta_at=<end of last sentence + 0.45>)` and
  `make_timeline(..., end_pad=CTA_LEN + 0.2)`. A circular wipe opens a dark stage, the YouTube icon drops in, then a
  white bar (logo avatar, "LogicCoreLab" typed in, "SCIENCE • SPACE • TECH", red SUBSCRIBE button, bell) flies in
  tilted and settles over the channel's navy grid backdrop (cyan + red glows, floating particles; not black, so it does not read as "video over"). A mouse cursor clicks SUBSCRIBE (shine sweep, ripple, confetti, gray "SUBSCRIBED") and then the
  bell (fills + rings). The YouTube icon is drawn unmodified in its brand colours (`engine.yt_icon`), only to point
  viewers to the channel. Pass the same `cta_at` to `autoscore.make` for the click and bell sounds.

## Production rules (house style)
- Visuals drawn in code (engine.py), icons from Twemoji (CC-BY 4.0, credit in the description).
- Music and sound effects self-synthesized (music/synthlib.py). No Higgsfield music.
- Higgsfield only for narration (text2speech_v2 / elevenlabs, voice "Harrison").
- Verify facts against several sources. For trending or news topics, cite the sources in the description.
  Avoid unproven allegations about real people.
- After each project, report the credits it used and the credits left (Higgsfield `transactions` + `balance`).

## Sources
- TubeBuddy: https://www.tubebuddy.com/blog/10-youtube-shorts-niches/
- Adam Connell, Shorts statistics: https://adamconnell.me/youtube-shorts-statistics/
- DemandSage: https://www.demandsage.com/youtube-shorts-statistics/
- OpusClip, length and retention: https://www.opus.pro/blog/ideal-youtube-shorts-length-format-retention
- Retention curve playbook: https://aibrify.com/blog/youtube-shorts-retention-curve-playbook
- Short-form retention editing: https://www.asendify.co/blog/short-form-retention-editing/
- JoinBrands best practices: https://joinbrands.com/blog/youtube-shorts-best-practices/

## Owner workflow (standing, 2026-12-16)
- Delivery, per short and one at a time: video file, then cover, then a text FILE `out/<name>_youtube_text.md`
  (sent as its own file right after the cover) holding the title, the English description to paste, and a full,
  faithful Turkish translation of that description (sources and credits translated too). Chat text between file
  sends does not reliably show next to the files, so the texts must travel as a file. Never send files in a batch.
- End every project with Higgsfield credits used and credits left. Credits reset monthly on the 16th at ~18:13 UTC
  (~21:13 Turkey time): leftover credits are wiped and 600 are granted, so spend them before the reset.
- Topic research: scan current science/space news (and the literature behind it) for viral-ready facts; verify every
  number against a primary source and list the sources in the description.
- Real footage is allowed when it is public domain or royalty-free, with commentary/explanation on top. NASA media
  (images-api.nasa.gov) is the default source: download into `shorts/_src/` (git-ignored), lay it out with
  `shorts/footage.py` (sharp rounded panel + blurred full-frame background), credit "Video: NASA" on screen and in the
  description, and never imply NASA endorsement. Covers may use a frame of that footage (`shorts/footcover.py`).

### Credit permission (standing, 2026-12-16 evening)
- From now on, ask the owner BEFORE every Higgsfield call that spends credits (including narration TTS). Say what will be
  generated and the estimated cost (16 TTS clips for a batch of 4 shorts cost ~15 credits), and wait for a yes.
- Free work (code visuals, self-made music/sfx, NASA footage, rendering) needs no permission.
