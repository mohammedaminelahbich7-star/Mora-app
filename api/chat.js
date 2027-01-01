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
  const models = [process.env.GEMINI_MODEL, "gemini-flash-latest", "gemini-2.5-flash", "gemini-2.0-flash"].filter(Boolean);
  let last = null;
  for (const model of models) {
    try {
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": key },
        body: JSON.stringify({
          systemInstruction: { parts: [{ text: SYSTEM }] },
          contents,
          generationConfig: { temperature: 0.4, maxOutputTokens: 1024, thinkingConfig: { thinkingBudget: 0 } }
        })
      });
      const j = await r.json().catch(() => ({}));
      const text = j && j.candidates && j.candidates[0] && j.candidates[0].content && (j.candidates[0].content.parts || []).map(p => p.text || "").join("").trim();
      if (r.ok && text) { res.status(200).json({ reply: text, model }); return; }
      last = { model, status: r.status, error: (j && j.error && j.error.message || "").slice(0, 200) };
      if (r.status === 400 || r.status === 401 || r.status === 403) break;
    } catch (e) { last = { model, error: String(e && e.message || e).slice(0, 200) }; }
  }
  res.status(502).json({ fallback: true, detail: last });
};
