#!/usr/bin/env python3
"""Injects real places (OpenStreetMap, ODbL) and real city photos (Wikimedia Commons) into /discover/.
Input: tools/data/places.json (built from Overpass) and tools/data/photo-credits.json.
Run: python3 tools/build_places.py"""
import json, os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
D = os.path.join(ROOT, "tools", "data")
places = json.load(open(os.path.join(D, "places.json"), encoding="utf-8"))
cred = json.load(open(os.path.join(D, "photo-credits.json"), encoding="utf-8"))

CATS = [("sights", "المزارات والمعالم", "fa-landmark"), ("restaurants", "مطاعم", "fa-utensils"), ("hotels", "فنادق ودور ضيافة", "fa-hotel"),
        ("health", "مستشفيات ومصحات", "fa-hospital"), ("pharmacies", "صيدليات", "fa-prescription-bottle-medical"), ("labs", "مختبرات التحاليل", "fa-flask-vial"), ("nightlife", "ملاهي وسهرات", "fa-champagne-glasses")]
CSS = """<style>.pl-tabs{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 12px}.pl-tabs button{font:inherit;font-weight:700;border:1px solid var(--line);background:var(--bg);border-radius:999px;padding:7px 14px;cursor:pointer}.pl-tabs button.on{background:var(--green);color:#fff;border-color:var(--green)}
.pl-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}.pl{display:flex;gap:10px;align-items:flex-start;border:1px solid var(--line);border-radius:14px;padding:12px;background:#fff}.pl i{color:var(--gold);margin-top:5px}.pl b{display:block;line-height:1.5}.pl small{display:block;color:var(--muted)}.pl a{font-weight:700;font-size:.88rem;color:var(--green);text-decoration:none}.pl-g{display:none}.pl-g.on{display:block}.credit{font-size:.75rem;opacity:.8;margin-top:6px}.credit a{color:inherit}</style>"""

def section(cid, ar, city_la):
    p = places.get(cid, {})
    tabs, groups = [], []
    for i, (k, lab, ic) in enumerate(CATS):
        items = p.get(k, [])
        if not items: continue
        on = " on" if not tabs else ""
        tabs.append(f'<button type="button" class="{on.strip()}" data-g="{k}"><i class="fas {ic}"></i> {lab} ({len(items)})</button>')
        cards = []
        for it in items:
            sub = " · ".join(E(x) for x in [it.get("alt", ""), it.get("addr", ""), it.get("kind", "")] if x)
            tel = f' · <a href="tel:{E(it["phone"])}" dir="ltr">{E(it["phone"])}</a>' if it.get("phone") else ""
            maps = f'https://www.google.com/maps/search/?api=1&query={it["lat"]},{it["lon"]}'
            img = f'<img src="{E(it["img"])}" alt="" loading="lazy" style="width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:10px;margin-bottom:6px">' if it.get("img") else ""
            colst = ' style="flex-direction:column"' if img else ''
            hidst = ' style="display:none"' if img else ''
            cards.append(f'<div class="pl"{colst}>{img}<i class="fas {ic}"{hidst}></i><div><b>{E(it["name"])}</b>{"<small>"+sub+"</small>" if sub else ""}<a href="{maps}" target="_blank" rel="noopener"><i class="fas fa-location-dot" style="color:inherit;margin:0"></i> الخريطة</a>{tel}</div></div>')
        note = '<p class="note">صيدلية الحراسة كتبدل كل نهار: تأكد من اللائحة المحلية أو اتصل بـ 141 فحالة الطوارئ الطبية.</p>' if k == "pharmacies" else ('<p class="note">الطوارئ: 141 (الإسعاف) · 15 (الوقاية المدنية) · 19 (الشرطة).</p>' if k == "health" else "")
        groups.append(f'<div class="pl-g{on}" data-g="{k}"><div class="pl-list">{"".join(cards)}</div>{note}</div>')
    if not tabs: return ""
    m = E(city_la)
    btns = "".join(f'<a href="/market/?cat={c}&city={m}#sell"><i class="fas {i}"></i> {l}</a>' for c, i, l in [("restaurants","fa-utensils","مطعم"),("hotels","fa-hotel","فندق أو رياض"),("health","fa-hospital","مصحة، صيدلية، مختبر"),("nightlife","fa-champagne-glasses","سهرات"),("tourism","fa-mountain-sun","جولة أو مزار"),("services","fa-handshake","خدمة")])
    biz = f'''<div class="card" id="biz" style="border:2px solid #d9a441"><h2><i class="fas fa-store" style="color:#c1272d"></i> سجل محلك فـ{E(ar)} مجاناً</h2><p style="margin:0 0 10px">عندك مطعم، فندق، صيدلية، مختبر ولا خدمة؟ زيد الصور والهاتف والعنوان، ومن بعد المراجعة كيبان هنا للزوار.</p><div class="acts">{btns}</div><div class="pl-list biz-list" style="display:none;margin-top:14px"></div></div>
  <script src="/config.js"></script><script src="/cityads.js" defer></script>'''
    return f'''<!--places:start-->{CSS}
  {biz}
  <div class="card" id="places"><h2>أماكن فـ{E(ar)}: مزارات، ماكلة، مبيت، صحة وسهرات</h2>
    <div class="pl-tabs">{"".join(tabs)}</div>{"".join(groups)}
    <p class="note">الأسماء والمواقع من OpenStreetMap (© مساهمو OpenStreetMap، ODbL)، والصور من Wikimedia Commons. تأكد من الأوقات قبل ما تمشي. عندك مشروع ما كاينش هنا؟ <a href="/market/#sell">نشر إعلان بالمجان</a>.</p>
  </div>
  <script>document.querySelectorAll('#places .pl-tabs button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('#places [data-g]').forEach(x=>x.classList.toggle('on',x.dataset.g===b.dataset.g));}});</script>
<!--places:end-->'''

# city pages
for cid in sorted(os.listdir(os.path.join(ROOT, "discover"))):
    f = os.path.join(ROOT, "discover", cid, "index.html")
    if not os.path.isfile(f): continue
    s = open(f, encoding="utf-8").read()
    s = re.sub(r"<!--places:start-->.*?<!--places:end-->\n?", "", s, flags=re.S)
    ar = re.search(r"<h1>([^<]+)<small>([^<]+)</small>", s)
    sec = section(cid, ar.group(1), ar.group(2))
    if sec: s = s.replace('<main class="wrap">', '<main class="wrap">\n' + sec, 1)
    if cid in cred and os.path.exists(os.path.join(ROOT, "discover", "img", f"city-{cid}.webp")):
        s = re.sub(r"/discover/img/[a-z0-9-]+\.webp", f"/discover/img/city-{cid}.webp", s)
        c = cred[cid]
        credit = f'<div class="credit">الصورة: {E(c["artist"] or "Wikimedia Commons")} · {E(c["license"])} · <a href="{E(c["page"])}" target="_blank" rel="noopener">Wikimedia Commons</a></div>'
        s = re.sub(r'<div class="credit">.*?</div>', "", s)
        s = s.replace("</h1></div></section>", "</h1>" + credit + "</div></section>", 1)
        s = s.replace("الصورة توضيحية. ", "")
    open(f, "w", encoding="utf-8").write(s)
    print(cid, "places" if sec else "-", "photo" if cid in cred else "")

# discover index: use real photo for every city that has one
f = os.path.join(ROOT, "discover", "index.html"); s = open(f, encoding="utf-8").read()
def fix(m):
    cid = m.group(1)
    return m.group(0) if cid not in cred else f'["{cid}",{m.group(2)}"city-{cid}",'
s = re.sub(r'\["([a-z]+)",((?:"[^"]*",){3})"[^"]*",', fix, s)
open(f, "w", encoding="utf-8").write(s)
