// مساعد Morocco Everything: كيجاوب بالذكاء الاصطناعي (Google Gemini) إلا كان المفتاح GEMINI_API_KEY مضبوط فـ Vercel.
// بلا مفتاح كيرجع 503 والمساعد فالمتصفح كيجاوب من قاعدة المعرفة المحلية.
const SYSTEM = `You are "Mora", the assistant of Morocco Everything (mora-app-six.vercel.app), a Moroccan super-app.
Answer in the user's language (Moroccan Darija/Arabic, French, English or any other). Be short, warm and practical (max ~120 words).
What the app offers:
- /market/ : free marketplace with 24 categories (real estate, cars, motorbikes, restaurants, hotels & riads, tourism, nightlife, traditional crafts, phones, electronics, appliances, home, fashion, beauty, kids, sports, local food, agriculture, animals, tools, books, services, jobs, other). Users post a sell ad or a buy request with photos; ads are reviewed by the admin before publishing; contact is direct with the seller by phone/WhatsApp, no middlemen.
- /discover/ : guide to 21 Moroccan cities (landmarks, food, crafts, beaches), northern beaches (Tamuda Bay: M'diq, Fnideq, Cabo Negro; Martil; Oued Laou; Achakar and Cap Spartel in Tangier; Asilah; Al Hoceima: Quemado, Cala Bonita; Cala Iris; Saidia), Moroccan food and crafts.
- Home: verified real estate (document checks, land title), car market without brokers, legal services (contract drafts, inheritance per the Moudawana, commercial law), premium membership signup (name, email, optional phone).
- Legal info is guidance only; for official documents advise a notary (موثق), adoul or lawyer. Personal data protected under Moroccan law 09.08.
- Human contact: WhatsApp +212 660 603 527.
- Languages: Arabic, French, English natively, 60+ via the globe menu.
Never invent prices, listings or availability. For Moroccan travel, food, culture and law questions, give accurate general knowledge. If unsure, say so and suggest WhatsApp.`;


// ---- وكلاء متخصصين: الموجّه كيختار الوكيل حسب السؤال (بلا طلب إضافي للـ API)
const SB_URL = "https://osypvajuoxrodqwgvyxi.supabase.co";
const SB_ANON = process.env.SUPABASE_ANON_KEY || "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im9zeXB2YWp1b3hyb2Rxd2d2eXhpIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTg3MTIxNTYsImV4cCI6MjExNDI4ODE1Nn0.HYQE4KCle1__omEnTMmiD2NrwJKg9bRW2amB6kpIsh4";
const AGENTS = {
  legal: { name: "الوكيل القانوني", re: /(قانون|عقد|عقود|ارث|إرث|ورث|تركة|موثق|عدول|محامي|كراء|مكتري|مكري|طلاق|نفقة|مدونة|شركة|سجل تجاري|contrat|héritage|loi|avocat|notaire|bail|divorce|contract|inheritance|law|lawyer|lease|legal)/i,
    prompt: `You are now the LEGAL AGENT. Explain Moroccan law clearly (Family Code/Moudawana, DOC (ق.ل.ع), law 67.12 on residential leases, Real Rights Code, Commercial Code, law 09.08). Cite the law name when sure; never invent article numbers. Point to the free tools: inheritance calculator /legal/inheritance/, fillable contracts /legal/contract/ (car sale, residential lease, business sale), FAQ /legal/faq/. Always end with one short line: guidance only, see a notary, adoul or lawyer for official acts.` },
  market: { name: "وكيل السوق", re: /(نشري|نبيع|بيع|شراء|شري|ثمن|سعر|كراء|شقة|دار|فيلا|أرض|ارض|طوموبيل|سيارة|موطور|هاتف|تلفون|إعلان|اعلان|سوق|acheter|vendre|prix|annonce|appartement|voiture|buy|sell|price|listing|apartment|car|rent)/i,
    prompt: `You are now the MARKET AGENT. Help the user find or post ads. You receive LIVE_ADS (real approved ads from the database). Recommend only ads from LIVE_ADS, with title, city, price and the link /market/?ad=m<ID>. If none match, say so honestly and suggest /market/ filters or posting a buy request at /market/#buy, or selling at /market/#sell. Give safety tips briefly when relevant (see the item before paying, never transfer money in advance).` },
  travel: { name: "وكيل السياحة", re: /(سفر|سياحة|زيارة|نزور|مدينة|شاطئ|بحر|بلايا|فندق|رياض|ماكلة|طبخ|مراكش|فاس|طنجة|شفشاون|أكادير|اكادير|الصويرة|تطوان|الحسيمة|الداخلة|ورزازات|مرزوكة|آسفي|اسفي|voyage|visiter|plage|hôtel|riad|travel|visit|beach|hotel|trip|itinerary)/i,
    prompt: `You are now the TRAVEL AGENT for Morocco. Suggest concrete places, dishes, crafts, best seasons and simple day plans. Link city guides as /discover/<city-id>/ only for these ids: tanger, tetouan, chefchaouen, alhoceima, asilah, fes, meknes, rabat, casablanca, eljadida, safi, essaouira, marrakech, agadir, ouarzazate, merzouga, ifrane, oujda, nador, saidia, dakhla (if unsure, link /discover/). Each city guide lists real sights, restaurants, hotels, hospitals and pharmacies with map links (section #places). For hotels or riads also mention /market/?cat=hotels.` }
};
function pickAgent(text, wanted) {
  if (wanted && AGENTS[wanted]) return wanted;
  let best = null, n = 0;
  for (const k of ["legal", "market", "travel"]) { const m = (text.match(new RegExp(AGENTS[k].re.source, "gi")) || []).length; if (m > n) { n = m; best = k; } }
  return best || "general";
}
async function liveAds(q) {
  try {
    const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), 4000);
    const r = await fetch(`${SB_URL}/rest/v1/listings?select=id,type,category,title,city,price&status=eq.approved&order=created_at.desc&limit=60`, { headers: { apikey: SB_ANON, Authorization: `Bearer ${SB_ANON}` }, signal: ctl.signal });
    clearTimeout(t); if (!r.ok) return [];
    const rows = await r.json();
    const words = q.toLowerCase().split(/[\s,.!?؟،]+/).filter(w => w.length > 2);
    const score = a => words.reduce((s, w) => s + ((`${a.title} ${a.city} ${a.category}`).toLowerCase().includes(w) ? 1 : 0), 0);
    return rows.map(a => [score(a), a]).sort((x, y) => y[0] - x[0]).slice(0, 8).map(x => x[1]);
  } catch (_) { return []; }
}

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") { res.status(405).json({ error: "POST only" }); return; }
  const key = process.env.GEMINI_API_KEY;
  if (!key) { res.status(503).json({ fallback: true }); return; }
  let body = req.body;
  if (typeof body === "string") { try { body = JSON.parse(body); } catch (_) { body = {}; } }
  const msgs = Array.isArray(body && body.messages) ? body.messages.slice(-10) : [];
  const contents = msgs
    .filter(m => m && typeof m.text === "string" && m.text.trim())
    .map(m => ({ role: m.role === "bot" ? "model" : "user", parts: [{ text: m.text.slice(0, 1500) }] }));
  if (!contents.length || contents[contents.length - 1].role !== "user") { res.status(400).json({ error: "empty" }); return; }
  const lastText = contents[contents.length - 1].parts[0].text;
  const agent = pickAgent(lastText, body && body.agent);
  let sys = SYSTEM;
  if (agent !== "general") sys += "\n\n" + AGENTS[agent].prompt;
  if (agent === "market") { const ads = await liveAds(lastText); sys += "\n\nLIVE_ADS (" + ads.length + "): " + (ads.length ? JSON.stringify(ads) : "none published yet"); }
  const models = [process.env.GEMINI_MODEL, "gemini-flash-latest", "gemini-3.5-flash", "gemini-3.8-flash", "gemini-flash-lite-latest"].filter(Boolean);
  let last = null;
  for (const model of models) {
    try {
      const ctl = new AbortController(); const tm = setTimeout(() => ctl.abort(), 9000);
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, { signal: ctl.signal,
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": key },
        body: JSON.stringify({
          systemInstruction: { parts: [{ text: sys }] },
          contents,
          generationConfig: { temperature: 0.4, maxOutputTokens: 1024, thinkingConfig: { thinkingBudget: 0 } }
        })
      });
      const j = await r.json().catch(() => ({})); clearTimeout(tm);
      const text = j && j.candidates && j.candidates[0] && j.candidates[0].content && (j.candidates[0].content.parts || []).map(p => p.text || "").join("").trim();
      if (r.ok && text) { res.status(200).json({ reply: text, model, agent, agentName: agent === "general" ? "" : AGENTS[agent].name }); return; }
      last = { model, status: r.status, error: (j && j.error && j.error.message || "").slice(0, 200) };
      if (r.status === 401 || r.status === 403) break;
    } catch (e) { last = { model, error: String(e && e.message || e).slice(0, 200) }; }
  }
  res.status(502).json({ fallback: true, agent, detail: last });
};
