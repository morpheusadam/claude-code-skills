"""Free local helpers for Persian test videos (tube-farsi).

Run with:  python -X utf8 fa_video.py <command> ...   (never -I: it hides the --user packages)
Needs:     pip install --user arabic-reshaper python-bidi pillow   and ffmpeg on PATH
Config:    FFMPEG=<path to ffmpeg>   (default: ffmpeg found on PATH)
           FA_FONTS_DIR=<folder with .ttf files>   (default: ../assets/fonts next to this script)

Commands:
  loud  in.wav out.wav            two-pass loudnorm to -14 LUFS, true peak -1.5, 48 kHz
  card  "متن" out.png [WxH]        Persian title card in brand colours (default 1920x1080)
  demo  outdir                    5 s sample: card + ASS subtitle + countdown bar + audio (needs outdir/voice.wav)

Import:  from fa_video import fa, card, write_ass, render_still, loudnorm
"""
import json, os, re, shutil, subprocess, sys

_HERE = os.path.dirname(os.path.abspath(__file__))
FF = os.environ.get("FFMPEG") or shutil.which("ffmpeg") or "ffmpeg"
FONTS = os.environ.get("FA_FONTS_DIR") or os.path.normpath(os.path.join(_HERE, "..", "assets", "fonts"))
NAVY, YELLOW, RED, GREEN, WHITE = (20, 33, 61), (255, 214, 10), (229, 32, 46), (46, 204, 113), (255, 248, 231)


def fa(text):
    """Shape Persian for Pillow (no raqm here). base_dir='R' keeps RTL order even when a line starts with Latin/digits."""
    import arabic_reshaper
    from bidi.algorithm import get_display
    return get_display(arabic_reshaper.reshape(text), base_dir="R")


def card(text, out, size=(1920, 1080), font="Vazirmatn-800.ttf", px=110, fg=YELLOW, bg=NAVY, y=None):
    from PIL import Image, ImageDraw, ImageFont
    W, H = size
    im = Image.new("RGB", size, bg); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(os.path.join(FONTS, font), px)
    lines = [fa(l) for l in text.split("\n")]
    total = len(lines) * int(px * 1.35)
    yy = (H - total) // 2 if y is None else y
    for l in lines:
        d.text(((W - d.textlength(l, font=f)) / 2, yy), l, font=f, fill=fg, stroke_width=max(2, px // 18), stroke_fill=(0, 0, 0))
        yy += int(px * 1.35)
    im.save(out)
    return out


def _ts(sec):
    h, r = divmod(sec, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def write_ass(cues, out, size=(1920, 1080), px=64, margin_v=90):
    """cues = [(start_s, end_s, "متن فارسی"), ...]. libass shapes RTL itself; Encoding -1 = auto direction
    (Encoding 1 puts a trailing Latin word like IQ on the wrong side). Highlight a word with {\\c&H0AD6FF&}...{\\c&HE7F8FF&}."""
    W, H = size
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Vazirmatn Bold,{px},&H00E7F8FF,&H66000000,&H66000000,0,0,0,0,100,100,0,0,3,10,0,2,80,80,{margin_v},-1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    body = "".join(f"Dialogue: 0,{_ts(a)},{_ts(b)},Sub,,0,0,0,,{t}\n" for a, b, t in cues)
    open(out, "w", encoding="utf-8").write(head + body)
    return out


def _esc(p):
    return p.replace("\\", "/").replace(":", "\\:")


def render_still(image, audio, out, seconds, ass=None, bar=True, size=(1920, 1080)):
    """Still image + optional ASS subtitles + red countdown bar that empties over `seconds` + audio -> H.264/AAC mp4."""
    W, H = size
    inputs = ["-loop", "1", "-framerate", "30", "-i", image, "-i", audio]
    chain = "[0:v]"
    if bar:
        inputs += ["-f", "lavfi", "-i", f"color=c=0xE5202E:s={W}x24:r=30"]
        chain = f"[0:v][2:v]overlay=x='-W*t/{seconds}':y=H-24:shortest=1"   # drawbox w=t fails at init; overlay works
    vf = chain + ("," if bar else "") + (f"ass='{_esc(ass)}':fontsdir='{_esc(FONTS)}'," if ass else "") + "format=yuv420p[v]"
    cmd = [FF, "-y", "-loglevel", "error", *inputs, "-filter_complex", vf, "-map", "[v]", "-map", "1:a",
           "-t", str(seconds), "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high",
           "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]
    subprocess.run(cmd, check=True)
    return out


def loudnorm(src, dst, I=-14, TP=-1.5, LRA=11):
    """Two-pass EBU R128. One pass on Piper voice gave -14.9; two-pass is closer (very short clips may stay ~0.7 low)."""
    p = subprocess.run([FF, "-hide_banner", "-i", src, "-af", f"loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p.stderr).group(0))
    af = (f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", src, "-af", af, "-ar", "48000", dst], check=True)
    return m


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(0)
    if a[0] == "loud":
        print(loudnorm(a[1], a[2]))
    elif a[0] == "card":
        size = tuple(int(x) for x in a[3].split("x")) if len(a) > 3 else (1920, 1080)
        print(card(a[1].replace("\\n", "\n"), a[2], size=size))
    elif a[0] == "demo":
        o = a[1]
        card("سؤال ۳ از ۱۰: کدوم خط بلندتره؟", os.path.join(o, "card.png"))
        write_ass([(0, 2.4, "ده ثانیه وقت داری،"), (2.4, 5, "جوابت رو نگه دار. {\\c&H0AD6FF&}آماده‌ای؟")],
                  os.path.join(o, "sub.ass"))
        loudnorm(os.path.join(o, "voice.wav"), os.path.join(o, "voice_norm.wav"))
        print(render_still(os.path.join(o, "card.png"), os.path.join(o, "voice_norm.wav"), os.path.join(o, "demo.mp4"), 5,
                           ass=os.path.join(o, "sub.ass")))
