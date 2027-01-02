#!/usr/bin/env python3
"""Builds /legal/ pages (hub, inheritance calculator, contract templates, terms & privacy, FAQ).
Run: python3 tools/build_legal.py"""
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
B = "https://mora-app-six.vercel.app"

def shell(path, title, desc, h1, lead, content, script=""):
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{E(title)} | Morocco Everything</title>
  <meta name="description" content="{E(desc)}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Morocco Everything">
  <meta property="og:title" content="{E(title)} | Morocco Everything">
  <meta property="og:description" content="{E(desc)}">
  <meta property="og:url" content="{B}{path}">
  <meta property="og:image" content="{B}/og.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#006233">
  <link rel="canonical" href="{B}{path}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">
  <link rel="manifest" href="/manifest.webmanifest">
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <style>
    :root{{--green:#1e6b5c;--green-2:#2e8b74;--gold:#d9a441;--red:#c0563f;--ink:#1f2937;--muted:#6b7280;--bg:#faf7f2;--line:#ece6dc;--shadow:0 8px 28px rgba(31,41,55,.06)}}
    *{{box-sizing:border-box}} body{{margin:0;font-family:'Cairo',system-ui,Tahoma,sans-serif;background:var(--bg);color:var(--ink);line-height:1.8}}
    a{{color:inherit;text-decoration:none}} .wrap{{max-width:980px;margin:0 auto;padding:0 20px}}
    header{{position:sticky;top:0;z-index:60;background:var(--green);color:#fff}}
    .nav{{display:flex;align-items:center;justify-content:space-between;height:64px;gap:12px}}
    .logo{{font-weight:900}} .nav-r{{display:flex;align-items:center;gap:6px}}
    .top{{background:linear-gradient(140deg,#003d20,#006233);color:#fff;padding:40px 0 46px}}
    .crumb{{font-size:.85rem;opacity:.85}} .top h1{{margin:6px 0 6px;font-size:clamp(1.6rem,4vw,2.3rem);font-weight:900}} .top p{{margin:0;opacity:.9;max-width:680px}}
    main{{padding:28px 0 50px}}
    .card{{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px;box-shadow:var(--shadow);margin-bottom:18px}}
    .card h2{{margin:0 0 10px;font-size:1.25rem}} .card h3{{margin:16px 0 6px;font-size:1.05rem;color:var(--green)}}
    .grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}} @media(max-width:720px){{.grid{{grid-template-columns:1fr}}}}
    .tile{{display:flex;gap:14px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px;box-shadow:var(--shadow);transition:.2s}}
    .tile:hover{{transform:translateY(-3px);border-color:rgba(46,139,116,.35)}}
    .tile>i{{width:48px;height:48px;flex:none;border-radius:14px;display:grid;place-items:center;color:#fff;font-size:1.2rem;background:linear-gradient(135deg,var(--green-2),var(--green))}}
    .tile:nth-child(2)>i{{background:linear-gradient(135deg,#e2b55a,#c08a2c)}} .tile:nth-child(3)>i{{background:linear-gradient(135deg,#4f8fb0,#2f6786)}} .tile:nth-child(4)>i{{background:linear-gradient(135deg,#d47a5f,#b04e38)}}
    .tile h3{{margin:0;font-size:1.08rem}} .tile p{{margin:2px 0 0;color:var(--muted);font-size:.93rem}}
    label{{display:block;font-weight:700;font-size:.92rem;margin:10px 0 4px}}
    .field{{width:100%;padding:11px 13px;border:1px solid var(--line);border-radius:12px;font:inherit;background:#fcfbf9}}
    .field:focus{{outline:none;border-color:var(--green-2);box-shadow:0 0 0 4px rgba(46,139,116,.12)}}
    .row2{{display:grid;grid-template-columns:1fr 1fr;gap:12px}} @media(max-width:560px){{.row2{{grid-template-columns:1fr}}}}
    .btn{{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:12px 20px;border-radius:14px;font-weight:800;border:0;cursor:pointer;font-family:inherit;font-size:1rem}}
    .btn-primary{{background:var(--green);color:#fff}} .btn-gold{{background:var(--gold);color:#2a2110}} .btn-ghost{{background:#fff;color:var(--green);border:1px solid var(--line)}}
    .note{{background:#fff8ea;border:1px solid #f1deb0;color:#6b5420;border-radius:14px;padding:12px 14px;font-size:.9rem}}
    table{{width:100%;border-collapse:collapse;margin-top:10px}} th,td{{padding:10px;border-bottom:1px solid var(--line);text-align:start}} th{{color:var(--muted);font-size:.85rem}}
    td b{{color:var(--green)}} .bar{{height:8px;border-radius:8px;background:linear-gradient(90deg,var(--gold),var(--green-2))}}
    .chk{{display:flex;gap:8px;align-items:center;font-weight:600}} .chk input{{width:18px;height:18px}}
    details{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px;margin-bottom:10px}} summary{{font-weight:800;cursor:pointer}} details p{{color:var(--muted);margin:8px 0 0}}
    .doc{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:28px;white-space:pre-wrap;font-size:1rem;line-height:2}}
    footer{{text-align:center;color:var(--muted);padding:24px;font-size:.9rem}}
    @media print{{header,.top,.noprint,footer,.mtab,.mora-ai-btn,.gl{{display:none!important}} body{{background:#fff}} .doc{{border:0;padding:0}} main{{padding:0}}}}
  </style>
  <link rel="stylesheet" href="/theme.css">
</head>
<body>
<header><div class="wrap nav"><a class="logo" href="/">Morocco Everything</a><div class="nav-r"></div></div></header>
<section class="top"><div class="wrap"><div class="crumb"><a href="/">الرئيسية</a> › {"<a href=\"/legal/\">القانون</a>" + ("" if path=="/legal/" else " › " + E(h1)) if path.startswith("/legal/") else E(h1)}</div><h1>{E(h1)}</h1><p>{E(lead)}</p></div></section>
<main class="wrap">
{content}
</main>
<footer>© 2027 Morocco Everything · <a href="/legal/">القانون</a> · <a href="/legal/terms/">الشروط والخصوصية</a></footer>
{script}
<script src="/assistant.js" defer></script>
<script src="/tabbar.js" defer></script>
<script src="/lang.js"></script>
</body>
</html>
'''

DISC = '<p class="note noprint"><i class="fas fa-circle-info"></i> معلومات استرشادية مبنية على القانون المغربي، ما كتعوضش موثق أو عدول أو محامي. للحالات المعقدة أو الرسمية ارجع دائماً لمهني.</p>'

# ---------- hub
hub = shell("/legal/", "أدوات قانونية مغربية", "حاسبة الإرث حسب مدونة الأسرة، نماذج عقود قابلة للتعبئة والطباعة، وأسئلة قانونية شائعة.",
 "أدوات قانونية", "أدوات مجانية مبنية على القانون المغربي: احسب الإرث، عمّر عقد جاهز للطباعة، ولقى أجوبة لأسئلتك.", f'''
<div class="grid">
  <a class="tile" href="/legal/inheritance/"><i class="fas fa-users"></i><div><h3>حاسبة الإرث</h3><p>أنصبة الورثة حسب مدونة الأسرة، بالكسور والنسب والمبالغ.</p></div></a>
  <a class="tile" href="/legal/contract/"><i class="fas fa-file-signature"></i><div><h3>نماذج العقود</h3><p>بيع سيارة، كراء سكني، بيع أصل تجاري: عمّر وطبع أو حفظ PDF.</p></div></a>
  <a class="tile" href="/legal/faq/"><i class="fas fa-circle-question"></i><div><h3>أسئلة قانونية شائعة</h3><p>أجوبة مختصرة وواضحة.</p></div></a>
  <a class="tile" href="/legal/terms/"><i class="fas fa-shield-halved"></i><div><h3>الشروط والخصوصية</h3><p>شنو كنجمعو من معطيات وكيفاش كنحميوها (القانون 09.08).</p></div></a>
</div>
<div style="margin-top:18px">{DISC}</div>''')

# ---------- inheritance
inh_html = f'''
<div class="card noprint">
  <h2>شكون هما الورثة؟</h2>
  <div class="row2">
    <div><label for="sp">الزوج/الزوجة</label><select class="field" id="sp"><option value="none">ما كاينش</option><option value="husband">زوج (المتوفاة امرأة)</option><option value="wife1">زوجة وحدة</option><option value="wife2">زوجتين</option><option value="wife3">3 زوجات</option><option value="wife4">4 زوجات</option></select></div>
    <div><label for="estate">قيمة التركة بالدرهم (اختياري)</label><input class="field" id="estate" type="number" min="0" inputmode="numeric" placeholder="مثلاً 500000"></div>
  </div>
  <div class="row2">
    <div><label for="sons">عدد الأبناء الذكور</label><input class="field" id="sons" type="number" min="0" value="0" inputmode="numeric"></div>
    <div><label for="daus">عدد البنات</label><input class="field" id="daus" type="number" min="0" value="0" inputmode="numeric"></div>
  </div>
  <div class="row2" style="margin-top:8px">
    <label class="chk"><input type="checkbox" id="father"> الأب حي</label>
    <label class="chk"><input type="checkbox" id="mother"> الأم حية</label>
  </div>
  <div class="row2">
    <div><label for="bro">عدد الإخوة الأشقاء</label><input class="field" id="bro" type="number" min="0" value="0" inputmode="numeric"></div>
    <div><label for="sis">عدد الأخوات الشقيقات</label><input class="field" id="sis" type="number" min="0" value="0" inputmode="numeric"></div>
  </div>
  <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap"><button class="btn btn-primary" id="calc"><i class="fas fa-calculator"></i> احسب</button></div>
</div>
<div class="card" id="res" style="display:none"></div>
{DISC}
<p class="note noprint" style="margin-top:10px">الحاسبة كتغطي الحالات الشائعة (الزوجين، الأبناء، البنات، الأب، الأم، الإخوة والأخوات الأشقاء) على المذهب المالكي ومدونة الأسرة. ما كتحسبش الجد، الإخوة لأب أو لأم، الوصية الواجبة للأحفاد، ولا الديون والوصايا اللي كتخرج قبل القسمة.</p>
'''
inh_js = r'''<script>
(function(){
const $ = id => document.getElementById(id);
const gcd = (a,b) => b ? gcd(b, a % b) : Math.abs(a);
const F = (n,d=1) => { const g = gcd(n,d)||1; return {n:n/g, d:d/g}; };
const add = (a,b) => F(a.n*b.d + b.n*a.d, a.d*b.d);
const sub = (a,b) => F(a.n*b.d - b.n*a.d, a.d*b.d);
const mul = (a,b) => F(a.n*b.n, a.d*b.d);
const div = (a,b) => F(a.n*b.d, a.d*b.n);
const val = a => a.n / a.d;
const str = a => a.n === 0 ? "0" : a.d === 1 ? String(a.n) : a.n + "/" + a.d;
const int = id => Math.max(0, parseInt($(id).value || "0", 10) || 0);

function compute(){
  const sp = $("sp").value, sons = int("sons"), daus = int("daus"), father = $("father").checked, mother = $("mother").checked;
  let bro = int("bro"), sis = int("sis");
  const wives = sp.startsWith("wife") ? parseInt(sp.slice(4),10) : 0, husband = sp === "husband";
  const branch = sons + daus > 0;
  const notes = [];
  const H = []; // {key,label,count,fard (F|null), asaba weight}
  // الإخوة محجوبون بالابن والأب
  const siblingsTotal = bro + sis;
  if ((sons > 0 || father) && siblingsTotal) { notes.push("الإخوة والأخوات الأشقاء محجوبون " + (sons ? "بالابن" : "بالأب") + "."); }
  const sibActive = !(sons > 0 || father);
  if (husband) H.push({label:"الزوج", count:1, fard: branch ? F(1,4) : F(1,2), why: branch ? "الربع لوجود الفرع الوارث" : "النصف لعدم وجود الفرع الوارث", spouse:true});
  if (wives) H.push({label: wives > 1 ? "الزوجات (" + wives + ")" : "الزوجة", count:wives, fard: branch ? F(1,8) : F(1,4), why: (branch ? "الثمن لوجود الفرع الوارث" : "الربع لعدم وجود الفرع الوارث") + (wives>1 ? "، مقسوم بينهن" : ""), spouse:true});
  // الأم
  let umariyya = false;
  if (mother) {
    if (branch || siblingsTotal >= 2) H.push({label:"الأم", count:1, fard:F(1,6), why: branch ? "السدس لوجود الفرع الوارث" : "السدس لوجود جمع من الإخوة"});
    else if (father && (husband || wives) && !branch) { umariyya = true; H.push({label:"الأم", count:1, fard:null, umariyya:true, why:"ثلث الباقي بعد فرض الزوج/الزوجة (المسألة العمرية)"}); }
    else H.push({label:"الأم", count:1, fard:F(1,3), why:"الثلث لعدم وجود الفرع الوارث وجمع الإخوة"});
  }
  // البنات
  if (daus && !sons) H.push({label: daus>1 ? "البنات (" + daus + ")" : "البنت", count:daus, fard: daus>1 ? F(2,3) : F(1,2), why: daus>1 ? "الثلثان للبنتين فأكثر" : "النصف للبنت الواحدة"});
  // الأب
  if (father) {
    if (sons) H.push({label:"الأب", count:1, fard:F(1,6), why:"السدس لوجود الابن"});
    else if (daus) H.push({label:"الأب", count:1, fard:F(1,6), asabaW:1, why:"السدس فرضاً والباقي تعصيباً لوجود البنات"});
    else H.push({label:"الأب", count:1, fard:null, asabaW:1, why:"الباقي تعصيباً"});
  }
  // الأبناء
  if (sons) H.push({label: daus ? "الأبناء والبنات" : (sons>1 ? "الأبناء (" + sons + ")" : "الابن"), count: sons + daus, sons, daus, fard:null, asabaW:1, kids:true, why: daus ? "الباقي تعصيباً: للذكر مثل حظ الأنثيين" : "الباقي تعصيباً"});
  // الإخوة والأخوات
  if (sibActive && siblingsTotal) {
    if (bro) H.push({label: sis ? "الإخوة والأخوات الأشقاء" : (bro>1 ? "الإخوة الأشقاء (" + bro + ")" : "الأخ الشقيق"), count:bro+sis, sons:bro, daus:sis, fard:null, asabaW:1, kids:true, why: sis ? "الباقي تعصيباً: للذكر مثل حظ الأنثيين" : "الباقي تعصيباً"});
    else if (daus) H.push({label: sis>1 ? "الأخوات الشقيقات (" + sis + ")" : "الأخت الشقيقة", count:sis, fard:null, asabaW:1, why:"الباقي تعصيباً مع البنات (عصبة مع الغير)"});
    else H.push({label: sis>1 ? "الأخوات الشقيقات (" + sis + ")" : "الأخت الشقيقة", count:sis, fard: sis>1 ? F(2,3) : F(1,2), why: sis>1 ? "الثلثان" : "النصف"});
  }
  if (!H.length) return {err:"زيد على الأقل وارث واحد."};
  // الفروض
  let total = F(0);
  H.forEach(h => { h.share = F(0); if (h.fard) { h.share = h.fard; total = add(total, h.fard); } });
  if (umariyya) { const sp = H.find(h => h.spouse); const m = H.find(h => h.umariyya); m.share = mul(sub(F(1), sp.share), F(1,3)); total = add(total, m.share); }
  // العول
  if (val(total) > 1 + 1e-12) {
    notes.push("الفروض فاتت التركة، تطبق العول: كينقص نصيب كل واحد بنفس النسبة.");
    H.forEach(h => h.share = div(h.share, total)); total = F(1);
  }
  let rest = sub(F(1), total);
  const asaba = H.filter(h => h.asabaW);
  if (rest.n > 0 && asaba.length) {
    const a = asaba[0]; a.share = add(a.share, rest); rest = F(0);
  } else if (rest.n > 0) {
    const rad = H.filter(h => !h.spouse);
    if (rad.length) {
      notes.push("بقى شي حاجة بلا عاصب، كيترد على أصحاب الفروض (ما عدا الزوجين) بنسبة فروضهم.");
      const sum = rad.reduce((s,h) => add(s, h.share), F(0));
      rad.forEach(h => h.share = add(h.share, mul(rest, div(h.share, sum)))); rest = F(0);
    } else notes.push("الباقي (" + str(rest) + ") ما عندوش وارث من هاد اللائحة: حالة خاصة، ارجع لعدل أو موثق.");
  }
  return {H, rest, notes};
}

function money(x){ return Math.round(x).toLocaleString("ar-MA") + " درهم"; }
$("calc").addEventListener("click", () => {
  const r = compute(), box = $("res"); box.style.display = "";
  if (r.err) { box.innerHTML = '<p style="color:var(--red);font-weight:700;margin:0">' + r.err + '</p>'; return; }
  const est = parseFloat($("estate").value || "0") || 0;
  let rows = "";
  r.H.forEach(h => {
    const p = val(h.share) * 100;
    let per = "";
    if (h.kids && h.daus && h.sons) {
      const unit = div(h.share, F(2*h.sons + h.daus));
      per = "كل ذكر: " + str(mul(unit,F(2))) + (est ? " (" + money(val(unit)*2*est) + ")" : "") + "<br>كل أنثى: " + str(unit) + (est ? " (" + money(val(unit)*est) + ")" : "");
    } else if (h.count > 1) {
      const u = div(h.share, F(h.count)); per = "كل واحد: " + str(u) + (est ? " (" + money(val(u)*est) + ")" : "");
    }
    rows += `<tr><td><b>${h.label}</b><div style="color:var(--muted);font-size:.85rem">${h.why}</div></td><td><b>${str(h.share)}</b><div class="bar" style="width:${Math.max(4,p)}%"></div></td><td>${p.toFixed(2)}%${est ? "<br>" + money(val(h.share)*est) : ""}${per ? '<div style="color:var(--muted);font-size:.85rem">' + per + "</div>" : ""}</td></tr>`;
  });
  box.innerHTML = `<h2>النتيجة</h2><table><thead><tr><th>الوارث</th><th>النصيب</th><th>النسبة${est ? " والمبلغ" : ""}</th></tr></thead><tbody>${rows}</tbody></table>` +
    (r.notes.length ? '<div class="note" style="margin-top:12px">' + r.notes.join("<br>") + "</div>" : "") +
    '<div class="noprint" style="margin-top:14px;display:flex;gap:10px;flex-wrap:wrap"><button class="btn btn-ghost" onclick="window.print()"><i class="fas fa-print"></i> طبع / PDF</button><a class="btn btn-gold" target="_blank" rel="noopener" href="https://wa.me/212660603527?text=' + encodeURIComponent("سلام، بغيت مراجعة لحساب إرث من Morocco Everything") + '"><i class="fab fa-whatsapp"></i> طلب مراجعة</a></div>';
  box.scrollIntoView({behavior:"smooth", block:"start"});
});
})();
</script>'''
inh = shell("/legal/inheritance/", "حاسبة الإرث حسب مدونة الأسرة المغربية", "احسب أنصبة الورثة (الزوجين، الأبناء، البنات، الأب، الأم، الإخوة) حسب مدونة الأسرة والمذهب المالكي، بالكسور والنسب والمبالغ.",
 "حاسبة الإرث", "عمّر الورثة وقيمة التركة، وغادي تعطيك الحاسبة نصيب كل واحد بالكسر والنسبة والمبلغ، مع الشرح.", inh_html, inh_js)

# ---------- contracts
TPL = {
 "car": ("عقد بيع سيارة مستعملة", [("seller","اسم البائع الكامل"),("seller_id","رقم بطاقة البائع"),("buyer","اسم المشتري الكامل"),("buyer_id","رقم بطاقة المشتري"),("brand","الماركة والطراز"),("plate","رقم التسجيل (الماتريكول)"),("vin","رقم الإطار (الشاسي)"),("km","عدد الكيلومترات"),("price","الثمن بالدرهم"),("city","المدينة"),("date","التاريخ")],
 """عقد بيع سيارة مستعملة

بين الموقعين أسفله:
البائع: {seller}، الحامل للبطاقة الوطنية رقم {seller_id}،
والمشتري: {buyer}، الحامل للبطاقة الوطنية رقم {buyer_id}.

تم الاتفاق على ما يلي:

الفصل 1: موضوع العقد
يبيع البائع للمشتري، الذي يقبل، السيارة من نوع {brand}، المسجلة تحت رقم {plate}، رقم الإطار {vin}، وعداد المسافات يشير إلى {km} كلم.

الفصل 2: الثمن
تم البيع بثمن إجمالي قدره {price} درهم، يقر البائع بتوصله به كاملاً عند توقيع هذا العقد.

الفصل 3: الحالة والضمان
يقر المشتري بأنه عاين السيارة وجربها وقبلها على حالتها. ويصرح البائع بأن السيارة في ملكه، وخالية من أي رهن أو حجز أو تعرض، وأن وثائقها صحيحة، ويضمن العيوب الخفية وفق قانون الالتزامات والعقود.

الفصل 4: نقل الملكية
يلتزم الطرفان بالقيام بإجراءات نقل الملكية (تصحيح الإمضاء والتحويل بالمصالح المختصة) في أقرب الآجال، ويتحمل المشتري مصاريف التحويل ما لم يُتفق على خلاف ذلك. ويتحمل البائع كل المخالفات والالتزامات السابقة لتاريخ هذا العقد.

حرر بـ {city} بتاريخ {date}، في نظيرين.

توقيع البائع (مصحح الإمضاء)                توقيع المشتري (مصحح الإمضاء)"""),
 "rent": ("عقد كراء محل معد للسكنى", [("owner","اسم المكري"),("owner_id","رقم بطاقة المكري"),("tenant","اسم المكتري"),("tenant_id","رقم بطاقة المكتري"),("address","عنوان المحل"),("desc","وصف المحل (عدد الغرف...)"),("rent","السومة الكرائية الشهرية بالدرهم"),("deposit","الضمانة بالدرهم"),("start","تاريخ بداية الكراء"),("duration","مدة العقد"),("city","المدينة"),("date","التاريخ")],
 """عقد كراء محل معد للسكنى
(طبقاً للقانون رقم 67.12 المتعلق بتنظيم العلاقات التعاقدية بين المكري والمكتري للمحلات المعدة للسكنى أو للاستعمال المهني)

بين الموقعين أسفله:
المكري: {owner}، الحامل للبطاقة الوطنية رقم {owner_id}،
والمكتري: {tenant}، الحامل للبطاقة الوطنية رقم {tenant_id}.

الفصل 1: المحل
يكري المكري للمكتري المحل الكائن بـ {address}، ويتكون من: {desc}، قصد استعماله للسكنى فقط.

الفصل 2: المدة
يبتدئ الكراء من {start} لمدة {duration}، قابلة للتجديد وفق القانون.

الفصل 3: السومة الكرائية
حددت السومة الكرائية في {rent} درهم شهرياً، تؤدى في بداية كل شهر مقابل توصيل.

الفصل 4: الضمانة
دفع المكتري مبلغ {deposit} درهم كضمانة، ترد له عند انتهاء العقد بعد إرجاع المحل في الحالة التي تسلمه بها، مع خصم ما قد يكون بذمته.

الفصل 5: الالتزامات
يلتزم المكتري باستعمال المحل استعمالاً عادياً، وأداء الكراء وواجبات الماء والكهرباء في وقتها، وعدم كرائه من الباطن إلا بإذن كتابي. ويلتزم المكري بتسليم المحل في حالة جيدة وضمان الانتفاع الهادئ والقيام بالإصلاحات الكبرى.

الفصل 6: بيان وصفي
يُرفق بهذا العقد بيان بحالة المحل يوقعه الطرفان عند التسليم.

حرر بـ {city} بتاريخ {date}، في نظيرين.

توقيع المكري (مصحح الإمضاء)                توقيع المكتري (مصحح الإمضاء)"""),
 "fonds": ("عقد بيع أصل تجاري", [("seller","اسم البائع"),("seller_id","رقم بطاقة البائع"),("buyer","اسم المشتري"),("buyer_id","رقم بطاقة المشتري"),("activity","النشاط التجاري"),("address","عنوان الأصل التجاري"),("rc","رقم السجل التجاري"),("price","الثمن بالدرهم"),("city","المدينة"),("date","التاريخ")],
 """عقد بيع أصل تجاري
(مسودة للاستئناس، يُنصح بتحريره النهائي من طرف موثق أو محام)

بين الموقعين أسفله:
البائع: {seller}، الحامل للبطاقة الوطنية رقم {seller_id}،
والمشتري: {buyer}، الحامل للبطاقة الوطنية رقم {buyer_id}.

الفصل 1: موضوع البيع
يبيع البائع للمشتري الأصل التجاري المخصص لنشاط {activity}، الكائن بـ {address}، والمقيد بالسجل التجاري تحت رقم {rc}، ويشمل الاسم التجاري والزبناء والسمعة التجارية والحق في الكراء والمعدات المبينة في لائحة ملحقة، وفق مقتضيات مدونة التجارة.

الفصل 2: الثمن
حدد ثمن البيع في {price} درهم، مع بيان ثمن العناصر المعنوية والمعدات والبضائع كل على حدة في ملحق.

الفصل 3: التصريحات والضمانات
يصرح البائع بأن الأصل التجاري في ملكه، وخال من أي رهن أو امتياز أو حجز، ويقدم بيان رقم المعاملات والأرباح للسنوات الأخيرة.

الفصل 4: الإجراءات
يلتزم الطرفان بإجراءات الإيداع والنشر والتقييد في السجل التجاري المنصوص عليها في مدونة التجارة داخل الآجال القانونية، ولا يؤدى الثمن للبائع إلا بعد انصرام أجل تعرض الدائنين.

حرر بـ {city} بتاريخ {date}، في نظيرين.

توقيع البائع                توقيع المشتري"""),
}
import json
opts = "".join(f'<option value="{k}">{E(v[0])}</option>' for k, v in TPL.items())
con_html = f'''
<div class="card noprint">
  <label for="tpl">نوع العقد</label>
  <select class="field" id="tpl">{opts}</select>
  <div id="fields" class="row2" style="margin-top:6px"></div>
  <div style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
    <button class="btn btn-primary" id="prev"><i class="fas fa-eye"></i> عرض العقد</button>
    <button class="btn btn-ghost" id="print"><i class="fas fa-print"></i> طبع / حفظ PDF</button>
  </div>
</div>
<div class="doc" id="doc"></div>
<div style="margin-top:14px">{DISC}</div>
'''
con_js = '''<script>
(function(){
const T = ''' + json.dumps({k: {"t": v[0], "f": v[1], "b": v[2]} for k, v in TPL.items()}, ensure_ascii=False) + r''';
const $ = id => document.getElementById(id);
const esc = s => String(s ?? "").replace(/[&<>"']/g, m => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[m]));
function drawFields(){
  const t = T[$("tpl").value];
  $("fields").innerHTML = t.f.map(([k,l]) => `<div><label for="f_${k}">${l}</label><input class="field" id="f_${k}" data-k="${k}" ${k==="date"||k==="start"?'type="date"':k==="price"||k==="rent"||k==="deposit"||k==="km"?'type="number" inputmode="numeric"':'type="text"'}></div>`).join("");
  render();
}
function render(){
  const t = T[$("tpl").value];
  let b = esc(t.b);
  t.f.forEach(([k,l]) => { const v = ($("f_"+k)||{}).value; b = b.split("{"+k+"}").join(v ? "<b>" + esc(v) + "</b>" : '<span style="color:#b08a2c">................</span>'); });
  $("doc").innerHTML = b;
}
$("tpl").addEventListener("change", drawFields);
$("fields").addEventListener("input", render);
$("prev").addEventListener("click", () => { render(); $("doc").scrollIntoView({behavior:"smooth"}); });
$("print").addEventListener("click", () => { render(); window.print(); });
const q = new URLSearchParams(location.search).get("t"); if (q && T[q]) $("tpl").value = q;
drawFields();
})();
</script>'''
con = shell("/legal/contract/", "نماذج عقود مغربية قابلة للتعبئة", "نماذج عقود بيع سيارة مستعملة، كراء سكني (قانون 67.12) وبيع أصل تجاري: عمّر المعطيات واطبع العقد أو احفظه PDF.",
 "نماذج العقود", "اختار العقد، عمّر المعطيات، وشوف العقد جاهز للطباعة أو الحفظ PDF. ما كيتصيفط والو لحتى خادم: كلشي كيبقى فالهاتف ديالك.", con_html, con_js)

# ---------- FAQ
FAQ = [
 ("واش العقد المكتوب بيني وبين شخص آخر ملزم؟", "إيه، العقد عرفي ملزم للطرفين حسب قانون الالتزامات والعقود. لكن بعض العقود خاصها شكليات (تصحيح الإمضاء، أو عقد رسمي عند موثق أو عدول) باش تحتج بها على الغير، بحال بيع العقار."),
 ("بيع العقار خاصو موثق؟", "التصرفات الواردة على العقار خاصها تتحرر بمحرر رسمي (موثق أو عدول) أو بمحرر ثابت التاريخ من طرف محام مقبول للترافع أمام محكمة النقض، حسب المادة 4 من مدونة الحقوق العينية."),
 ("كراء الدار خاصو عقد مكتوب؟", "القانون 67.12 كيفرض أن عقد كراء السكنى يكون كتابي وثابت التاريخ، ومعاه بيان وصفي لحالة المحل."),
 ("شنو نتحقق منو قبل ما نشري طوموبيل مستعملة؟", "البطاقة الرمادية باسم البائع، رقم الشاسي مطابق، ما فيهاش رهن، الفحص التقني، وجرّبها عند ميكانيكي. ومن بعد صحح الإمضاء ودير التحويل."),
 ("كيفاش كيتقسم الإرث؟", "حسب مدونة الأسرة والمذهب المالكي: أصحاب الفروض كياخدو حصصهم المحددة، والباقي للعصبة. جرب الحاسبة ديالنا للحالات الشائعة."),
 ("واش Morocco Everything كتعطي استشارة قانونية رسمية؟", "لا. المعلومات والأدوات استرشادية باش تفهم حقوقك وتوجد راسك، وللحالات الرسمية خاصك موثق أو عدول أو محامي."),
]
faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in FAQ) + f'<div style="margin-top:14px">{DISC}</div>'
faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, ensure_ascii=False)
faq = shell("/legal/faq/", "أسئلة قانونية شائعة في المغرب", "أجوبة مختصرة على أسئلة العقود، العقار، الكراء، بيع السيارات والإرث في القانون المغربي.",
 "أسئلة قانونية شائعة", "أجوبة قصيرة وواضحة على الأسئلة اللي كتتعاود بزاف.", faq_html, f'<script type="application/ld+json">{faq_ld}</script>')

# ---------- terms & privacy (honest, matches how the app works today)
terms_html = '''
<div class="card">
  <h2>الشروط والخصوصية</h2>
  <p style="color:var(--muted)">آخر تحديث: 1 يناير 2027</p>
  <h3>1. شكون حنا</h3>
  <p>Morocco Everything (Mora-app) منصة مغربية كتجمع سوق إعلانات بين الناس، دليل المدن، وأدوات قانونية استرشادية. التواصل: واتساب +212660603527 أو البريد mohammedaminelahbich7@gmail.com.</p>
  <h3>2. المعطيات اللي كنجمعو</h3>
  <p>• عند التسجيل: الاسم، البريد الإلكتروني، الهاتف (اختياري) والاهتمام.<br>• عند نشر إعلان: العنوان، الوصف، الثمن، المدينة، الاسم، رقم الهاتف والتصاور.<br>• المساعد الذكي: الأسئلة اللي كتكتب كتصيفط لخدمة ذكاء اصطناعي (Google Gemini) باش تجاوبك، وما كنحفظوهاش عندنا.<br>• حاسبة الإرث ونماذج العقود: كيخدمو فالهاتف ديالك وما كيتصيفط منهم والو.</p>
  <h3>3. علاش كنستعملوها</h3>
  <p>باش ننشرو الإعلانات بعد المراجعة، نتواصلو معاك بخصوص حسابك أو إعلانك، ونعلموك بالجديد إلا سجلتي. ما كنبيعوش ولا كنشاركوش معطياتك مع حتى طرف ثالث لأغراض تجارية.</p>
  <h3>4. فين كتتحفظ</h3>
  <p>كتتحفظ عند مزود قاعدة البيانات Supabase فمركز بيانات فالاتحاد الأوروبي (باريس)، والموقع مستضاف عند Vercel. رقم الهاتف اللي فالإعلان كيبان للعموم باش يتاصلو بيك المشترين، وكتوافق على هادشي قبل النشر.</p>
  <h3>5. حقوقك (القانون 09.08)</h3>
  <p>عندك الحق تطلع على معطياتك، تصححها، أو تطلب حذفها أو حذف إعلانك فأي وقت، بمراسلتنا عبر واتساب أو البريد، وكنجاوبو فأقرب وقت.</p>
  <h3>6. قواعد السوق</h3>
  <p>• البائع مسؤول على صحة الإعلان ومطابقة المنتوج للوصف.<br>• ممنوع: المنتوجات الممنوعة قانونياً، الأسلحة، المخدرات، الحيوانات المحمية، المحتوى المخل، والنصب.<br>• كل إعلان كيتراجع قبل النشر، ويمكن نحيدو أي إعلان مخالف. وكاين زر تبليغ فكل إعلان.<br>• المنصة وسيط للتعارف فقط: البيع والدفع كيتم مباشرة بين الطرفين، وما كنمسكو حتى فلوس. عاين قبل ما تخلص وما تحولش الفلوس مسبقاً.</p>
  <h3>7. المعلومات القانونية</h3>
  <p>الأدوات والأجوبة القانونية استرشادية وما كتعوضش موثق أو عدول أو محامي.</p>
  <h3>8. التعديلات</h3>
  <p>يمكن نحدثو هاد الصفحة، والتاريخ فوق كيبين آخر تحديث.</p>
</div>'''
terms = shell("/legal/terms/", "الشروط وسياسة الخصوصية", "شروط استعمال Morocco Everything وسياسة الخصوصية: المعطيات اللي كنجمعو، فين كتتحفظ، وحقوقك حسب القانون 09.08.",
 "الشروط والخصوصية", "بوضوح: شنو كنجمعو، علاش، فين كيتحفظ، وكيفاش تحيدو.", terms_html)


about_html = '''
<div class="card"><h2>شنو هو Morocco Everything؟</h2><p>منصة مغربية مجانية كتجمع فتطبيق واحد: سوق مباشر بين الناس بلا سمسار، دليل لـ21 مدينة بالمزارات والمطاعم والفنادق والصحة، مساعد ذكي بالدارجة، وأدوات قانونية مبنية على القانون المغربي.</p>
<h3>علاش بنيناه</h3><p>باش أي مغربي أو زائر يلقى كلشي فبلاصة وحدة، بثقة: كل إعلان كيتراجع قبل ما يبان، وكاين زر تبليغ، والتواصل مباشر مع البائع.</p>
<h3>كيفاش كنحميو الثقة</h3><p>• مراجعة يدوية لكل إعلان ومحل قبل النشر<br>• شارة «مراجَع» وتاريخ النشر<br>• زر تبليغ فكل إعلان<br>• معطياتك محمية حسب القانون 09.08 (<a href="/legal/terms/" style="color:var(--green);font-weight:700">الشروط والخصوصية</a>)<br>• ما كنمسكوش الفلوس: البيع مباشر بين الطرفين</p>
<h3>شكون وراه</h3><p>مشروع مغربي مستقل، من تطوير محمد أمين لحبيش، وكيتطور بالذكاء الاصطناعي خطوة بخطوة.</p>
<h3>تواصل معنا</h3><p><a class="btn btn-primary" href="https://wa.me/212660603527" target="_blank" rel="noopener"><i class="fab fa-whatsapp"></i> واتساب</a> <a class="btn btn-ghost" href="mailto:mohammedaminelahbich7@gmail.com"><i class="fas fa-envelope"></i> البريد الإلكتروني</a></p></div>'''
about = shell("/about/", "من نحن", "Morocco Everything: منصة مغربية مجانية تجمع السوق، دليل المدن، المساعد الذكي والأدوات القانونية. تعرف علينا وتواصل معنا.", "من نحن", "منصة مغربية مجانية: بيع، شري، اكتشف، وسول.", about_html)

for p, html_ in [("about", about), ("legal", hub), ("legal/inheritance", inh), ("legal/contract", con), ("legal/faq", faq), ("legal/terms", terms)]:
    os.makedirs(os.path.join(ROOT, p), exist_ok=True)
    open(os.path.join(ROOT, p, "index.html"), "w", encoding="utf-8").write(html_)
    print("built", p)
