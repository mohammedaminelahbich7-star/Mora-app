// ذكاء اصطناعي للسوق: POST /api/ai {mode:"parse", q} -> فلاتر | {mode:"price", title, category, city, condition} -> تقدير الثمن
const CATS = "realestate,cars,bikes,restaurants,hotels,tourism,nightlife,crafts,phones,electronics,appliances,home,fashion,beauty,kids,sports,food,agri,animals,tools,books,health,services,jobs,other";
const CITIES = "Casablanca,Rabat,Marrakech,Fès,Tanger,Agadir,Meknès,Oujda,Kénitra,Tétouan,Chefchaouen,Al Hoceima,Asilah,Larache,Safi,El Jadida,Essaouira,Ouarzazate,Merzouga,Errachidia,Ifrane,Béni Mellal,Nador,Saïdia,Taroudant,Tiznit,Laâyoune,Dakhla";
let LAST = [];
async function gemini(key, prompt, image) {
  LAST = [];
  const cfgs = [{ temperature: 0.1, maxOutputTokens: 400, responseMimeType: "application/json", thinkingConfig: { thinkingBudget: 0 } }, { temperature: 0.1, maxOutputTokens: 600 }];
  for (const model of ["gemini-flash-lite-latest", process.env.GEMINI_MODEL, "gemini-flash-latest"].filter(Boolean)) {
    for (const generationConfig of cfgs) {
      try {
        const ctl = new AbortController(); const tm = setTimeout(() => ctl.abort(), 9000);
        const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, { signal: ctl.signal,
          method: "POST", headers: { "Content-Type": "application/json", "x-goog-api-key": key },
          body: JSON.stringify({ contents: [{ role: "user", parts: [{ text: prompt + "\nReply with the JSON only." }].concat(image ? [{ inline_data: { mime_type: image.mime, data: image.data } }] : []) }], generationConfig })
        });
        const j = await r.json().catch(() => ({})); clearTimeout(tm);
        const t = j.candidates && j.candidates[0] && j.candidates[0].content && (j.candidates[0].content.parts || []).map(p => p.text || "").join("");
        if (r.ok && t) { const m = t.match(/\{[\s\S]*\}/); if (m) return JSON.parse(m[0]); }
        LAST.push({ model, status: r.status, err: (j.error && j.error.message || "").slice(0, 160) });
        if (r.status !== 400) break;
      } catch (e) { LAST.push({ model, err: String(e && e.name || e) }); break; }
    }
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
  if (b.mode === "photo") {
    const m = /^data:(image\/(?:jpeg|png|webp));base64,([A-Za-z0-9+/=]+)$/.exec(String(b.image || ""));
    if (!m || m[2].length > 2500000) { res.status(400).json({ error: "image" }); return; }
    const out = await gemini(key, `You help a seller in Morocco post a classifieds ad from a photo. Look at the photo and return JSON:
{"title": "short ad title in Moroccan Darija/Arabic with brand/model if visible", "cat": one of [${CATS}], "desc": "2-3 short lines in Darija (Arabic script) with visible specs and condition", "condition": "new" or "used" or "", "low": number MAD or null, "high": number MAD or null}. Price = typical Moroccan second-hand market range; null if unclear.`, { mime: m[1], data: m[2] });
    if (!out) { res.status(502).json({ fallback: true }); return; }
    res.status(200).json(out); return;
  }
  res.status(400).json({ error: "mode" });
};
