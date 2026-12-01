# Package md -> designed HTML -> PDF (headless Edge/Chrome/Chromium). Rules: references/pdf-style.md
# Usage: python -X utf8 package_pdf.py "<package.md>" [--desktop] [--html-only]
# Browser: set PDF_BROWSER=<path to msedge/chrome/chromium> to override the auto-detect.
import re, sys, os, html, shutil, subprocess, tempfile

FONT_LINK = "https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;700;800;900&display=swap"
EDGE = [os.environ.get("PDF_BROWSER", ""),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] + [
        shutil.which(n) or "" for n in ("msedge", "microsoft-edge", "google-chrome", "chromium", "chromium-browser", "chrome")]
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
SCENES = {"S1": "قلاب", "S2": "عنوان پرده", "S3": "نقشه", "S4": "کارت عدد", "S5": "مقایسه",
          "S6": "خط زمان", "S7": "عکس/فوتیج", "S8": "بازی حدس", "S9": "لحظهٔ انسانی", "S10": "صفحهٔ پایانی"}
# (title, md-heading prefix, group, new page)
ORDER = [
    ("تیترها", None, "pack", False), ("تامبنیل", None, "pack", False),
    ("اسکریپت", "اسکریپت", "prod", True), ("نقشهٔ ادیت", "نقشهٔ ادیت", "prod", True),
    ("شات‌لیست", "شات‌لیست", "prod", True),
    ("توضیحات (کپی در Studio)", "توضیحات", "pub", True), ("فصل‌ها", "فصل‌ها", "pub", False),
    ("هشتگ و تگ", "هشتگ", "pub", False), ("شورت‌ها", "شورت‌ها", "pub", False),
    ("کامنت پین‌شده", "کامنت", "pub", False), ("پست Community", "پست", "pub", False),
    ("صفحهٔ پایانی و کارت‌ها", "صفحه‌ی پایانی", "pub", False),
    ("فکت‌شیت", "فکت‌شیت", "trust", True), ("مجوزها", "مجوزها", "trust", False),
    ("نتیجهٔ چک‌ها", "چک‌ها", "trust", True), ("بعد از انتشار", "بعد از انتشار", "trust", False),
]
GROUPS = {"pack": "بسته‌بندی", "prod": "تولید", "pub": "انتشار", "trust": "اعتبار و کنترل"}

def load(src):
    text = open(src, encoding="utf-8").read()
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.S)
    if m:
        for l in m.group(1).split("\n"):
            k, _, v = l.partition(":")
            meta[k.strip()] = v.strip().strip('"')
        text = text[m.end():]
    parts = re.split(r"^## ", text, flags=re.M)
    t = re.search(r"^# (.+)$", parts[0], flags=re.M)
    secs = {}
    for p in parts[1:]:
        name, _, body = p.partition("\n")
        secs[name.strip()] = body
    return meta, (t.group(1).strip() if t else ""), secs

def find(secs, prefix):
    return next((k for k in secs if k.startswith(prefix)), None)

SW = '<span class="hex"><span class="sw" style="background:{0}"></span><code>{0}</code></span>'

def status_chip(s):
    if re.match(r"^\s*(قطعی)", s): return "ok"
    if re.match(r"^\s*(تخمین)", s): return "est"
    if re.match(r"^\s*(نامعلوم|تأیید نشد|در اسکریپت نیامده|منابع ناهمخوان)", s): return "bad"
    return None

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", lambda m: "<code>%s</code>" % m.group(1), s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"(?<![\w/&])(#[0-9A-Fa-f]{6})\b", lambda m: SW.format(m.group(1)), s)
    s = s.replace("✅", '<span class="ck y">✓</span>').replace("❌", '<span class="ck n">✕</span>')
    s = re.sub(r"\((تخمین[^)]*)\)", r'<span class="pill est">\1</span>', s)
    return s

def ons_line(l):
    toks = re.findall(r"\[([^\]]+)\]", l)
    chips = "".join('<span class="ons">%s</span>' % inline(t) for t in toks)
    return '<div class="ons-row"><span class="lbl">روی صفحه</span>%s</div>' % chips

def vis_line(l):
    m = re.match(r"^\{(S\d+)\s*:?\s*(.*)\}\s*$", l)
    code, desc = (m.group(1), m.group(2)) if m else ("", l.strip("{}"))
    chip = '<span class="sc">%s<small>%s</small></span>' % (code, SCENES.get(code, "")) if code else ""
    return '<div class="vis"><span class="lbl">تصویر</span>%s<span class="vd">%s</span></div>' % (chip, inline(desc))

def beat(l):
    m = re.match(r"^(.*?)\s*\(([\d:]+)\s*تا\s*([\d:]+)\)\s*$", l)
    if not m:
        return "<h3>%s</h3>" % inline(l)
    return '<h3 class="beat"><span class="tm">%s – %s</span>%s</h3>' % (m.group(2), m.group(3), inline(m.group(1)))

def table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    head = "".join("<th>%s</th>" % inline(c) for c in cells[0])
    body = []
    for r in cells[2:]:
        tds = []
        for c in r:
            st = status_chip(c)
            if st:
                tds.append('<td><span class="pill %s">%s</span></td>' % (st, inline(c)))
            elif re.fullmatch(r"\*{0,2}S\d+\*{0,2}", c):
                tds.append('<td><span class="sc">%s</span></td>' % c.strip("*"))
            elif re.fullmatch(r"[\d:\s–\-]{1,13}", c):
                tds.append('<td class="nw">%s</td>' % c.replace(" – ", "–"))
            else:
                tds.append("<td>%s</td>" % inline(c))
        body.append("<tr>%s</tr>" % "".join(tds))
    return '<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (head, "".join(body))

def convert(md, script=False):
    lines, o, i = md.split("\n"), [], 0
    para = []
    def flush():
        if para:
            o.append('<p class="%s">%s</p>' % ("nar" if script else "tx", "<br>".join(para)))
            para.clear()
    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            flush(); j, buf = i + 1, []
            while j < len(lines) and not lines[j].startswith("```"):
                buf.append(lines[j]); j += 1
            o.append('<div class="copy"><span class="lbl">متن آماده برای کپی</span><pre>%s</pre></div>' % html.escape("\n".join(buf)))
            i = j + 1; continue
        if l.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i]); i += 1
            o.append(table(rows)); continue
        if re.match(r"^\s*- ", l):
            flush(); items = []
            while i < len(lines) and re.match(r"^\s*- ", lines[i]):
                it = re.sub(r"^\s*- ", "", lines[i])
                cls = ' class="done"' if it.startswith("[x]") else (' class="todo"' if it.startswith("[ ]") else "")
                it = re.sub(r"^\[[x ]\]\s*", "", it)
                items.append("<li%s>%s</li>" % (cls, inline(it))); i += 1
            o.append("<ul>%s</ul>" % "".join(items)); continue
        if l.startswith("### "):
            flush(); o.append(beat(l[4:]) if script else "<h3>%s</h3>" % inline(l[4:]))
        elif l.startswith("> "):
            flush(); o.append('<div class="note">%s</div>' % inline(l[2:]))
        elif l.startswith("{"):
            flush(); o.append(vis_line(l))
        elif l.startswith("[") and re.fullmatch(r"(\s*\[[^\]]+\]\s*)+", l):
            flush(); o.append(ons_line(l))
        elif l.strip():
            if not script:
                flush(); o.append('<p class="tx">%s</p>' % inline(l))
            else:
                para.append(inline(l))
        else:
            flush()
        i += 1
    flush()
    return "\n".join(o)

CSS = """
:root{--navy:#0E1726;--navy2:#16233A;--cream:#FFF8E7;--yellow:#FFD60A;--red:#E63946;--orange:#FF7A00;--teal:#2EC4B6;
--ink:#1A2233;--muted:#5B6478;--line:#DDE2EA;--soft:#F4F6F9;--paper:#fff;
--g-pack:#FFD60A;--g-prod:#2EC4B6;--g-pub:#FF7A00;--g-trust:#E63946}
@page{size:A4;margin:16mm 14mm 17mm;
 @bottom-left{content:counter(page, persian) " از " counter(pages, persian);font:500 8.5pt Vazirmatn;color:#5B6478}
 @bottom-right{content:string(doctitle);font:500 8.5pt Vazirmatn;color:#8A93A5}}
@page cover{margin:0;@bottom-left{content:none}@bottom-right{content:none}}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:Vazirmatn,Tahoma,sans-serif;font-size:11pt;line-height:1.85;color:var(--ink);background:var(--paper);
 font-feature-settings:"ss01";text-rendering:optimizeLegibility}
a{color:#0B5CAD;text-decoration:none;word-break:normal;overflow-wrap:anywhere}
td.nw{white-space:nowrap;direction:ltr;text-align:center;font-variant-numeric:tabular-nums}
b{font-weight:700;color:#0E1726}
code{direction:ltr;unicode-bidi:isolate;font-family:Consolas,monospace;font-size:9pt;background:var(--soft);border:1px solid var(--line);border-radius:4px;padding:0 4px}
/* cover */
.cover{page:cover;height:297mm;background:var(--navy);color:var(--cream);padding:30mm 22mm 20mm;display:flex;flex-direction:column;break-after:page}
.cover .kick{font-weight:700;font-size:10pt;letter-spacing:0;color:var(--yellow);margin-bottom:6mm}
.cover h1{string-set:doctitle content();font-size:30pt;line-height:1.45;font-weight:900;margin:0 0 6mm}
.cover .bar{width:38mm;height:3mm;background:var(--yellow);border-radius:2mm;margin-bottom:10mm}
.meta{display:flex;flex-wrap:wrap;gap:3mm;margin-bottom:12mm}
.meta span{border:1px solid #33435E;background:var(--navy2);border-radius:20px;padding:1.2mm 4.5mm;font-size:9.5pt}
.meta span i{font-style:normal;color:#9FB0C8;margin-left:2mm}
.cover .cnote{background:var(--navy2);border-right:3px solid var(--yellow);border-radius:6px;padding:4mm 5mm;font-size:10pt;color:#DCE3EE;margin-bottom:10mm}
.toc{columns:2;column-gap:10mm;font-size:10.5pt}
.toc div{break-inside:avoid;display:flex;align-items:center;gap:3mm;padding:1.6mm 0;border-bottom:1px solid #26354F}
.toc .n{font-weight:800;color:var(--navy);width:7mm;height:7mm;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:9pt}
.legend{margin-top:auto;display:flex;gap:6mm;font-size:9pt;color:#9FB0C8}
.legend span::before{content:"";display:inline-block;width:3mm;height:3mm;border-radius:1mm;margin-left:2mm;background:var(--c)}
/* sections */
section{margin-top:9mm}
section.pb{break-before:page;margin-top:0}
h2{display:flex;align-items:center;gap:3mm;font-size:17pt;font-weight:800;color:var(--navy);margin:0 0 4mm;padding-bottom:2.5mm;border-bottom:2px solid var(--line);break-after:avoid}
h2 .n{background:var(--g);color:var(--navy);font-size:11pt;width:9mm;height:9mm;border-radius:2.5mm;display:inline-flex;align-items:center;justify-content:center}
h2 .grp{margin-right:auto;font-size:8.5pt;font-weight:700;color:var(--navy);background:color-mix(in srgb,var(--g) 22%,#fff);border:1px solid var(--g);border-radius:20px;padding:0 3mm}
h3{font-size:12.5pt;font-weight:700;color:var(--navy);margin:5mm 0 2mm;break-after:avoid}
p.tx{margin:1.5mm 0}
/* script */
h3.beat{display:flex;align-items:center;gap:3mm;background:var(--navy);color:var(--cream);border-radius:6px;padding:2mm 4mm;margin:7mm 0 3mm}
h3.beat .tm{direction:ltr;unicode-bidi:isolate;font-size:9pt;font-weight:700;background:var(--yellow);color:var(--navy);border-radius:4px;padding:0 2.5mm}
p.nar{font-size:13pt;line-height:2.05;margin:2.5mm 0;color:#111827}
.lbl{font-size:8pt;font-weight:800;border-radius:4px;padding:0 2mm;margin-left:2.5mm;white-space:nowrap}
.vis{display:flex;align-items:center;flex-wrap:wrap;gap:1.5mm;background:#EAF8F6;border-right:3px solid var(--teal);border-radius:6px;padding:1.8mm 3mm;margin:2.5mm 0;font-size:10pt;color:#14524C;break-inside:avoid}
.vis .lbl{background:var(--teal);color:#06302C}
.sc{display:inline-flex;align-items:center;gap:1.5mm;background:var(--navy);color:var(--yellow);font-weight:800;font-size:8.5pt;border-radius:4px;padding:0 2mm;direction:ltr;unicode-bidi:isolate;white-space:nowrap}
.sc small{color:var(--cream);font-weight:500;font-size:8pt;direction:rtl}
.ons-row{display:flex;align-items:center;flex-wrap:wrap;gap:1.8mm;margin:2mm 0;break-inside:avoid}
.ons-row .lbl{background:#FFF1B8;color:#6B5400;border:1px solid #E8C200}
.ons{background:var(--navy);color:var(--yellow);font-weight:700;font-size:10pt;border-radius:5px;padding:.3mm 3mm}
.note{background:var(--soft);border:1px solid var(--line);border-right:3px solid var(--navy);border-radius:6px;padding:2.5mm 4mm;font-size:10pt;color:#344054;margin:2mm 0 4mm}
/* tables */
table{width:100%;border-collapse:separate;border-spacing:0;margin:3mm 0;font-size:9pt;line-height:1.6;border:1px solid var(--line);border-radius:6px;overflow:hidden}
thead{display:table-header-group}
th{background:var(--navy);color:var(--cream);font-weight:700;text-align:right;padding:2mm 2.5mm}
td{padding:1.8mm 2.5mm;text-align:right;vertical-align:top;border-top:1px solid var(--line);word-break:break-word}
tbody tr:nth-child(even) td{background:#F7F9FC}
tr{break-inside:avoid}
.pill{display:inline-block;border-radius:20px;padding:0 2.5mm;font-size:8.5pt;font-weight:700;line-height:1.7}
.pill.ok{background:#DDF5F2;color:#0F5A52;border:1px solid #9ADFD6}
.pill.est{background:#FFE9D6;color:#8A3B00;border:1px solid #FFC08A}
.pill.bad{background:#FDE2E4;color:#8E1B24;border:1px solid #F4A6AD}
/* lists, checks, copy boxes */
ul{margin:2mm 0;padding-right:5mm}
li{margin:1mm 0}
li.done,li.todo{list-style:none;margin-right:-5mm;padding:1.2mm 3mm;border-radius:5px;margin-bottom:1.2mm}
li.done{background:#EAF8F6}li.done::before{content:"✓";color:#0F5A52;font-weight:900;margin-left:2.5mm}
li.todo{background:#FFF4E5}li.todo::before{content:"○";color:#8A3B00;font-weight:900;margin-left:2.5mm}
.ck{font-weight:900;padding:0 1mm;border-radius:3px}.ck.y{color:#0F5A52;background:#DDF5F2}.ck.n{color:#8E1B24;background:#FDE2E4}
.copy{border:1px dashed #9AA5B8;border-radius:6px;padding:2mm 3mm 1mm;margin:3mm 0;break-inside:avoid}
.copy .lbl{background:var(--soft);color:var(--muted);border:1px solid var(--line)}
pre{white-space:pre-wrap;font-family:inherit;font-size:10.5pt;line-height:1.9;margin:1.5mm 0 0;direction:rtl}
.hex{white-space:nowrap}
.sw{display:inline-block;width:3.6mm;height:3.6mm;border-radius:1mm;border:1px solid rgba(0,0,0,.35);vertical-align:-0.5mm;margin-left:1mm}
"""

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts")

def font_faces():
    # local OFL copies from Google Fonts first (offline-safe), Google CDN as fallback
    out = []
    for w in (400, 500, 700, 800, 900):
        p = os.path.abspath(os.path.join(FONT_DIR, "Vazirmatn-%d.ttf" % w))
        if os.path.exists(p):
            out.append("@font-face{font-family:Vazirmatn;font-weight:%d;font-style:normal;src:url('file:///%s') format('truetype')}"
                       % (w, p.replace("\\", "/")))
    return "\n".join(out)

def build(src):
    meta, title, secs = load(src)
    pack = secs.get(find(secs, "بسته‌بندی") or "", "")
    k = pack.find("**متن تامبنیل:**")
    parts = {"تیترها": pack[:k] if k >= 0 else pack, "تامبنیل": pack[k:] if k >= 0 else "ندارد"}
    script_key = find(secs, "اسکریپت")
    note = ""
    if script_key:
        m = re.search(r"^> (.+)$", secs[script_key], flags=re.M)
        if m: note = inline(m.group(1))
    body, toc, n = [], [], 0
    for t, pref, g, brk in ORDER:
        md = parts.get(t) if pref is None else secs.get(find(secs, pref) or "", None)
        if md is None:
            if t == "شات‌لیست":
                continue
            md = "ندارد"
        n += 1
        num = str(n).zfill(2).translate(FA)
        toc.append('<div><span class="n" style="background:var(--g-%s)">%s</span>%s</div>' % (g, num, t))
        cls = ' class="pb"' if brk else ""
        body.append('<section%s style="--g:var(--g-%s)"><h2><span class="n">%s</span>%s<span class="grp">%s</span></h2>%s</section>'
                    % (cls, g, num, t, GROUPS[g], convert(md, script=(t == "اسکریپت"))))
    chips = [("ستون", meta.get("pillar", "")), ("وضعیت", meta.get("status", "")),
             ("کلیدواژه", meta.get("keyword", "")), ("تاریخ", meta.get("created", "").translate(FA))]
    meta_html = "".join('<span><i>%s</i>%s</span>' % (a, html.escape(b)) for a, b in chips if b)
    legend = "".join('<span style="--c:var(--g-%s)">%s</span>' % (g, v) for g, v in GROUPS.items())
    cover = ('<div class="cover"><div class="kick">بستهٔ کامل ویدیو</div><h1>%s</h1><div class="bar"></div>'
             '<div class="meta">%s</div>%s<div class="toc">%s</div><div class="legend">%s</div></div>'
             % (html.escape(title), meta_html, ('<div class="cnote">%s</div>' % note) if note else "", "".join(toc), legend))
    return ('<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><title>%s</title>'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="%s" rel="stylesheet"><style>%s\n%s</style></head><body>%s%s</body></html>'
            % (html.escape(title), FONT_LINK, font_faces(), CSS.replace("string(doctitle)", '"%s"' % title.replace('"', "'")), cover, "\n".join(body)))

def main():
    src = sys.argv[1]
    doc = build(src)
    tmp = tempfile.mkdtemp(prefix="pkgpdf_")
    h = os.path.join(tmp, "package.html")
    open(h, "w", encoding="utf-8").write(doc)
    print("html", h)
    if "--html-only" in sys.argv:
        return
    edge = next((p for p in EDGE if p and os.path.exists(p)), None)
    if not edge:
        sys.exit("No Edge/Chrome/Chromium found; set PDF_BROWSER=<path>")
    pdf = os.path.splitext(src)[0] + ".pdf"
    tmp = os.path.join(os.path.dirname(h), "out.pdf")
    subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    "--user-data-dir=" + os.path.join(os.path.dirname(h), "edge"),
                    "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                    "--print-to-pdf=" + tmp, "file:///" + h.replace("\\", "/")], check=True, timeout=180)
    if not os.path.exists(tmp):
        sys.exit("The browser did not write the PDF")
    shutil.copyfile(tmp, pdf)
    print("pdf", pdf, os.path.getsize(pdf))
    if "--desktop" in sys.argv:
        home = os.path.expanduser("~")
        for d in (os.path.join(home, "OneDrive", "Desktop"), os.path.join(home, "Desktop")):
            if os.path.isdir(d):
                shutil.copy2(pdf, d); print("copy", os.path.join(d, os.path.basename(pdf))); break

if __name__ == "__main__":
    main()
