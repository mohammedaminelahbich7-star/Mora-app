// ذكاء اصطناعي للسوق: POST /api/ai {mode:"parse", q} -> فلاتر | {mode:"price", title, category, city, condition} -> تقدير الثمن
const CATS = "realestate,cars,bikes,restaurants,hotels,tourism,nightlife,crafts,phones,electronics,appliances,home,fashion,beauty,kids,sports,food,agri,animals,tools,books,health,services,jobs,other";
const CITIES = "Casablanca,Rabat,Marrakech,Fès,Tanger,Agadir,Meknès,Oujda,Kénitra,Tétouan,Chefchaouen,Al Hoceima,Asilah,Larache,Safi,El Jadida,Essaouira,Ouarzazate,Merzouga,Errachidia,Ifrane,Béni Mellal,Nador,Saïdia,Taroudant,Tiznit,Laâyoune,Dakhla";
let LAST = [];
async function gemini(key, prompt) {
  LAST = [];
  for (const model of [process.env.GEMINI_MODEL, "gemini-flash-latest", "gemini-3.5-flash", "gemini-3.8-flash", "gemini-flash-lite-latest"].filter(Boolean)) {
    try {
      const ctl = new AbortController(); const tm = setTimeout(() => ctl.abort(), 9000);
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, { signal: ctl.signal,
        method: "POST", headers: { "Content-Type": "application/json", "x-goog-api-key": key },
        body: JSON.stringify({ contents: [{ role: "user", parts: [{ text: prompt }] }], generationConfig: { temperature: 0.1, maxOutputTokens: 400, responseMimeType: "application/json", thinkingConfig: { thinkingBudget: 0 } } })
      });
      const j = await r.json().catch(() => ({})); clearTimeout(tm);
      const t = j.candidates && j.candidates[0] && j.candidates[0].content && (j.candidates[0].content.parts || []).map(p => p.text || "").join("");
      if (r.ok && t) return JSON.parse(t);
      LAST.push({ model, status: r.status, err: (j.error && j.error.message || "").slice(0, 160) });
      if ([401, 403].includes(r.status)) break;
    } catch (_) {}
  }
  return null;
}
module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") { res.status(405).end(); return; }
  const key = process.env.GEMINI_API_KEY; if (!key) { res.status(503).json({ fallback: true }); return; }
  let b = req.body; if (typeof b === "string") { try { b = JSON.parse(b); } catch (_) { b = {}; } }
  b = b || {};
  const clip = (s, n) => String(s || "").slice(0, n);
  if (b.mode === "parse") {
    const out = await gemini(key, `Extract marketplace search filters from this Moroccan user query (Darija, Arabic, French or English). Query: "${clip(b.q, 200)}"
Return JSON: {"cat": one of [${CATS}] or "", "city": one of [${CITIES}] or "", "type": "sell" if they want to buy existing offers (default) or "", "min": number MAD or null, "max": number MAD or null, "keywords": "1-3 short words for the item itself, same language as query, no city/price words"}.
Money: "مليون" in Moroccan speech = 10,000 MAD (e.g. 8 مليون = 80000), "ألف/الف" = 1000 MAD unless clearly dirham, "k" = 1000.`);
    if (!out) { res.status(502).json({ fallback: true, detail: LAST }); return; }
    res.status(200).json(out); return;
  }
  if (b.mode === "price") {
    const out = await gemini(key, `You estimate fair second-hand/market prices in Morocco in MAD for a classifieds ad. Item: "${clip(b.title, 120)}", category: ${clip(b.category, 20)}, city: ${clip(b.city, 30)}, condition: ${clip(b.condition, 20) || "unknown"}. Details: "${clip(b.desc, 300)}".
Return JSON {"low": number, "high": number, "note": "one short sentence in Moroccan Darija (Arabic script) explaining the main factor"}. If impossible to estimate (too vague), return {"low": null, "high": null, "note": "short Darija sentence asking for model/size/year"}.`);
    if (!out) { res.status(502).json({ fallback: true, detail: LAST }); return; }
    res.status(200).json(out); return;
  }
  res.status(400).json({ error: "mode" });
};
