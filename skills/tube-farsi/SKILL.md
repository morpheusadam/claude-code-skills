---
name: tube-farsi
description: Persian faceless knowledge/explainer YouTube channel in Chizomiz style (countries & geopolitics, weapons & nuclear, brands & business, disasters, history, science). Use for any idea, title, thumbnail text, script, description or Short for this channel. Built: Popular-wall idea source + outlier check, data-backed title rules from 935 Chizomiz titles, thumbnail rule + template, explainer voice and script timeline (14-20 min + Shorts) with fact sheet, YouTube policy checklist, sourced viral patterns, channel setup + per-video workflow (description, tags, chapters, end screen, Shorts, analytics), master idea-to-publish order + per-video package, tested free local production pipeline (scripts/fa_video.py), linked youtube-agent (yt-*) helper skills.
---

# tube-farsi: کانال دانستنی و توضیحی فارسی (هم‌سبک چیزومیز، بدون چهره)

Direction: a Persian explainer channel in the style of Chizomiz (@ChizomizTV, used only as a public style reference). Pillars: countries & geopolitics, weapons & nuclear, brands & business, disasters, history, science. Topic source = the **Popular wall**: a local folder of top videos you collect (for example the most-viewed videos of 15-20 English reference channels, saved as a list with title, views, channel median and link; set its path yourself, e.g. `<your-folder>/popular-wall/`). Take only the topic; facts, script, visuals and voice are your own. Channel name and brand are decided LAST.

## Ideas
Pick ideas from the Popular wall. For each: outlier ratio (views ÷ that channel's median), check whether a strong Persian version already exists (free search, see `title-rules.md` §4), one-sentence angle, pillar, keyword. Rules in `references/viral-patterns.md`.

## Titles
Before writing or reviewing any title, read `references/title-rules.md` (from all 935 Chizomiz titles):
- Subject first, one hook only, 35–65 characters with the hook in the first 40.
- Strongest features: «ترین», «تاریخچه X», «از کجا میاره / چرا», a «،» structure. Weak: list numbers, «با N … آشنا شوید» (banned), `|` (banned).
- Use one of templates A–F. Deliver 3 candidates from 2 templates + 1 pick, and run the 6-point checklist. Every claim in a title has 2 sources.

## Thumbnails
Before designing or reviewing any thumbnail, read `references/thumbnail-rules.md`:
- Template «سوژه‌ی بزرگ + متن راز + راهنمای نگاه». One subject, 2–4 bold Persian words that do not repeat the title, warm saturated colour, one eye guide, logo spot bottom-left left empty.
- Own images or free licences only (licence recorded). No gore, victims or visual lies.
- Brand palette is ON HOLD until the channel name is chosen.

## Scripts, voice & hooks
Before writing or reviewing any script, hook or Short, read `references/voice.md` (the channel voice: per-channel patterns with real quotes, analogy bank, allowed humour, before/after, read-aloud test; wins on voice) and `references/script-rules.md` (timeline, fact sheet, checklist). Optional voice profile for the `yt-*` helpers: `~/.claude/youtube/voice.md` (point it to this skill):
- Narrator: a curious, precise storyteller; «شما»; colloquial Persian; sentences 8–16 words; an Iranian analogy in every technical part.
- Timeline: 14–20 min long video (hook 15 s → known context → 3 promises → 3 acts → human moment + bridge → «خلاصه» → comment question). Shorts 45–60 s. Open loop every 60–90 s.
- Fact sheet first: every number has 2 sources, otherwise say «هنوز معلوم نیست». Run the checklist. TTS text follows the Piper rules in `production-pipeline.md`.

## YouTube rules
Before publishing anything (title, thumbnail, script, description, Short, AI voice/visuals), read `references/youtube-rules.md` and pass its checklist:
- Covers spam/clickbait, copyright, reused content and translation of other videos (YPP), advertiser-friendly limits for war/disaster/weapons topics, AI disclosure and made-for-kids.
- When a rule is marked "needs confirmation", choose the safe option.

## Viral patterns
Before choosing an idea or packaging a video, read `references/viral-patterns.md` and run its 15-item checklist:
- Proven topic + one new angle (about 80% proven, 20% test).
- Legitbait: the title/thumbnail promise must be delivered in the video, or high CTR + low AVD kills distribution.
- Second 0 = the hook, no intro; show, don't tell.
- Re-hook every 60–120 s (open loops between acts); end with a comment question, no long goodbye.
- 3–5 Shorts from acts 2–3 (hook in 1–2 s, loop ending).
- Don't judge CTR early; if CTR is low but AVD is good, change title/thumbnail.

## Channel setup & video workflow
For channel setup (handle rules, logo/banner, about text, trailer, playlists, fonts, watermark) or any per-video step (keyword research, voice/visuals/edit, description, tags, chapters, end screen, cards, Shorts, analytics), read `references/channel-and-video-workflow.md`. Key specs (official unless noted):
- Banner 2560×1440, min 2048×1152, ≤6MB; text inside centre 1546×423 (official safe area 1235×338 at min size). Profile ≤15MB, shows at 98 px; make 800×800 (third-party). Watermark square ≥150×150, <1MB.
- Handle 3–30 chars; never mix Persian and Latin script in one handle. Max 14 channel links.
- Keywords: free YouTube autocomplete (`suggestqueries.google.com`, `client=youtube`) + `yt-dlp "ytsearch20:..."` (add your own proxy flag only if your network needs one).
- Description ≤5000 chars, but keep Persian ≤2500 (API may count bytes); keyword in first 100 chars; up to 3 hashtags; main sources listed at the end. Tags: little weight.
- Chapters: first 00:00, ≥3, each ≥10 s; 00:00 is the hook, never «مقدمه».
- End screen in the last 5–20 s, max 4 elements, leave ~15 s; cards max 5.
- Shorts ≤3 min, vertical; 3–5 self-contained clips per long video; set "Related video" to the long one.
- Fonts: Vazirmatn, Estedad (OFL, confirmed); Lalezar needs a test first. Max 2 fonts. Media: own visuals and maps first; Pexels/Pixabay/Wikimedia free licences; music only from YouTube Audio Library.
- Review at 48 h / 7 d / 28 d. Official: half of channels have CTR 2–10%. Test & Compare (≤3 variants, desktop, winner by watch-time share, not for Shorts).
- Upload rhythm (opinion, one person): 1 long + 2–3 Shorts a week; review after 8 videos.
- If this file conflicts with script/title/viral rules, those win (no intro, colloquial voice).

## Make a video: master order + package
For "make a video / full package / what's next for this idea", follow `references/video-package-template.md`:
- 14 steps from idea to post-publish review; each row points to the file that owns that rule (the source file wins on conflict).
- Fact sheet → title + thumbnail text → script, all before any image or audio is made.
- Deliver one note in your scripts folder (e.g. `<your-folder>/Scripts/`) from the template: 3 titles + 1 pick, thumbnail text + brief, fact-sheet table (claim | source 1 | source 2 | certainty), script, description, chapters, hashtags, 3–5 Shorts, pinned comment, community post, licences, checks.

## Edit template & colours
For any edit, visuals, colours, on-screen text, scene layout or edit plan, read `references/edit-style.md` and follow it exactly:
- Palette v1 (fixed until the channel name; only hex codes may change later): bg `#0E1726`, text `#FFF8E7`, highlight `#FFD60A`, danger `#E63946`, second `#FF7A00`, positive `#2EC4B6`; max 2 highlights per scene; main country always yellow.
- Only Vazirmatn + Estedad; on-screen text ≤ 6 words; Persian digits.
- Every video is built only from scene codes S1–S10 (hook, act card, map, number card, comparison, timeline, photo, guess game, human moment, end screen); a visual change every 3–6 s.
- Every package (and PDF) carries an «نقشهٔ ادیت» table per script section (time, section, scene code, visual, on-screen text, highlight colour, music/SFX, source/licence) and passes the edit checklist §10.

## PDF package design
Every package PDF follows the standard template in `references/pdf-style.md`.
- Build it only with `python -X utf8 scripts/package_pdf.py "<package.md>" [--desktop]`. Never hand-made HTML.
- Font is Vazirmatn only, embedded from `assets/fonts/` (OFL). Persian digits.
- Navy cover with a colour-numbered contents list.
- Four colour groups: packaging yellow, production teal, publishing orange, verification red.
- Script pages:
  - Beat bars with a yellow time chip.
  - A teal «تصویر» callout carrying the scene-code chip.
  - «روی صفحه» chips.
- Tables have a navy header and zebra rows. Status cells become pills: قطعی green, تخمین orange, نامعلوم red.
- After building, render the key pages to PNG with `pymupdf` and look at them. Confirm Vazirmatn is among the embedded fonts.
- Every package has a «شات‌لیست» section after the edit map:
  - One table per sequence, with these columns: shot, time, scene code, framing/move, visual, on-screen text, sound.
  - Shots run 3–8 s.
  - It ends with an asset list giving each asset's source and licence.
  - In the PDF it is part of the production group and starts on a new page.

## Production pipeline
To make images, voice, subtitles or the final mp4, read `references/production-pipeline.md` and use `scripts/fa_video.py` (`python -X utf8`, never `-I`):
- Persian in Pillow only via `fa()` (reshaper + bidi, `base_dir="R"`); burned-in subtitles via ASS with `Encoding -1`. Always eye-check one frame.
- Voice: the channel owner's own recording first, Piper as backup; two-pass loudnorm to -14 LUFS, TP ≤ -1.5.
- Output: H.264 High crf 18, 30 fps, yuv420p, AAC 192k 48 kHz; long 1920×1080, Shorts 1080×1920.
- Commands: `loud in out`, `card "متن" out.png [WxH]`, `demo outdir`; import `card`, `write_ass`, `render_still`, `loudnorm`.
- Config: `FFMPEG` (default: ffmpeg on PATH), `FA_FONTS_DIR` (default: `assets/fonts/`); `PDF_BROWSER` for `package_pdf.py` (default: auto-detect Edge/Chrome/Chromium).

## Helper skills: youtube-agent plugin (optional)
The plugin `youtube-agent` (github.com/jakeschincariol/youtube-agent-skill, MIT) gives 10 English workflow skills. Use them as structure; **tube-farsi rules always win**, output is always Persian. They read `~/.claude/youtube/voice.md` (explainer voice, points to this skill).

| Task | Helper skill | How to combine |
|---|---|---|
| Find winning ideas | `youtube-agent:yt-viral` | Rank by outlier multiple (views ÷ channel median); data from the Popular wall / yt-dlp, not paid APIs |
| Script + hook | `youtube-agent:yt-script` | Use its hook formulas for options only; timeline, voice and checklist from `script-rules.md` |
| Title + thumbnail pairing | `youtube-agent:yt-package` | Templates from `title-rules.md` / `thumbnail-rules.md`; use its "pairing" lint (thumbnail text must not repeat the title) |
| Edit from transcript | `youtube-agent:yt-edit` | Dead-air/retake timecodes only; filler detection is English-only |
| Retention export | `youtube-agent:yt-retention` | `retention.py` is numeric and works for Persian |
| Shorts from a long video | `youtube-agent:yt-shorts` | 3–5 Shorts from acts 2–3, 1–2 s hook, loop (`viral-patterns.md`) |
| Chapters | `youtube-agent:yt-chapters` | Validate YouTube chapter rules; write chapter names in Persian ourselves |
| Description, tags, search | `youtube-agent:yt-seo` | Keyword in first 100 chars; main sources at the end |
| Comment replies | `youtube-agent:yt-comment` | Draft only; the channel owner posts them |
| Weekly plan / channel audit | `youtube-agent:yt-plan`, `youtube-agent:yt-audit` | Capacity = one person |

Script caveats: `title.py`, `hookscore.py`, `chapters.py` keywords and `deadair.py` filler use English word lists, so their word checks false-flag Persian. Trust only their length, number and timing checks. On Windows run Python with `PYTHONUTF8=1` (or `-X utf8`).

## Fixed rules
- Take only the topic from global reference videos. Facts are re-checked; script, visuals and voice are always your own (never a translation; copyright and reused-content rules).
- Politically neutral: no partisan side, no insult to any country or people. No gore, no weapon how-tos.
- Every number or claim has 2 sources, otherwise «هنوز معلوم نیست».
- Data source for patterns: yt-dlp (free). Budget zero: free tools first.

## Known gaps
Not yet tested: Google Trends for Persian keywords; big Persian channels' about/playlist patterns; Shorts safe area and trailer length are third-party numbers. Pipeline not yet tested end to end: a real human voice track, concat of many scenes, maps/motion graphics, music under voice, full 14–20 min render time.
