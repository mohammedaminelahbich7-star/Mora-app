/* مساعد Mora: زر عائم + نافذة دردشة. كيسول /api/chat (ذكاء اصطناعي) وإلا ما خدمش كيجاوب من قاعدة معرفة محلية. */
(function () {
  if (window.__moraAssistant) return; window.__moraAssistant = true;
  var p = location.pathname;
  var LANG = p.indexOf("/fr") === 0 ? "fr" : p.indexOf("/en") === 0 ? "en" : (new URLSearchParams(location.search).get("lang") || localStorage.getItem("mora-lang") || "ar");
  if (["ar", "fr", "en"].indexOf(LANG) < 0) LANG = "ar";
  var RTL = LANG === "ar";
  var WA = "https://wa.me/212660603527?text=";
  var T = {
    ar: { title: "مساعد Mora", sub: "سولني على أي حاجة فالتطبيق", hi: "مرحبا! أنا Mora، المساعد ديال Morocco Everything. سولني على السوق، المدن، الشواطئ، الماكلة، العقار، السيارات ولا الأسئلة القانونية.", ph: "كتب سؤالك...", send: "صيفط", wa: "كلم إنسان فواتساب", unk: "ما فهمتش مزيان السؤال. جرب تسولني بطريقة أخرى، ولا تواصل معنا فواتساب وغادي نجاوبوك.", typing: "كيكتب...", chips: ["كيفاش ننشر إعلان؟", "شواطئ الشمال", "شنو كاين فمراكش؟", "حساب الإرث", "التسجيل"] },
    fr: { title: "Assistant Mora", sub: "Posez-moi vos questions", hi: "Bonjour ! Je suis Mora, l'assistant de Morocco Everything. Demandez-moi : marché, villes, plages, cuisine, immobilier, voitures ou questions juridiques.", ph: "Votre question...", send: "Envoyer", wa: "Parler à un humain sur WhatsApp", unk: "Je n'ai pas bien compris. Reformulez, ou contactez-nous sur WhatsApp.", typing: "écrit...", chips: ["Publier une annonce", "Plages du Nord", "Que voir à Marrakech ?", "Héritage", "Inscription"] },
    en: { title: "Mora assistant", sub: "Ask me anything about the app", hi: "Hi! I'm Mora, the Morocco Everything assistant. Ask me about the market, cities, beaches, food, real estate, cars or legal questions.", ph: "Type your question...", send: "Send", wa: "Talk to a human on WhatsApp", unk: "I didn't quite get that. Try rephrasing, or reach us on WhatsApp.", typing: "typing...", chips: ["How do I post an ad?", "Northern beaches", "What's in Marrakech?", "Inheritance", "Sign up"] }
  }[LANG];
  var M = LANG === "ar" ? "" : "?lang=" + LANG;
  var HOME = LANG === "ar" ? "/" : "/" + LANG + "/";

  // قاعدة المعرفة: [كلمات مفتاحية, {ar, fr, en}, [روابط]]
  var KB = [
    [["اعلان", "إعلان", "ننشر", "نبيع", "بيع", "نشر", "annonce", "publier", "vendre", "post", "sell", "ad "], {
      ar: "ساهلة: دخل للسوق، ضغط على \"بيع منتوج\"، اختار الفئة والفئة الفرعية، زيد الصور والثمن والمدينة ورقمك. الإعلان كيتراجع من الإدارة وكيتنشر بالمجان، والمشتري كيتواصل معاك مباشرة بلا سمسرة.",
      fr: "Simple : ouvrez le marché, appuyez sur « Vendre », choisissez la catégorie, ajoutez photos, prix, ville et téléphone. L'annonce est vérifiée puis publiée gratuitement ; l'acheteur vous contacte directement.",
      en: "Easy: open the market, tap \"Sell\", pick a category, add photos, price, city and phone. Ads are reviewed then published for free, and buyers contact you directly, no middlemen."
    }, [["/market/" + M, { ar: "السوق", fr: "Marché", en: "Market" }]]],
    [["نشري", "شراء", "نقلب", "طلب", "acheter", "cherche", "buy", "looking"], {
      ar: "فالسوق تقدر تقلب بالفئة والمدينة، ولا تنشر \"طلب شراء\" وتخلي البائعين يتواصلو معاك.",
      fr: "Dans le marché, filtrez par catégorie et ville, ou publiez une « demande d'achat » pour que les vendeurs vous contactent.",
      en: "In the market, filter by category and city, or post a \"buy request\" so sellers contact you."
    }, [["/market/" + M, { ar: "السوق", fr: "Marché", en: "Market" }]]],
    [["شاطئ", "شواطئ", "بحر", "البحر", "الشمال", "plage", "mer", "nord", "beach", "sea", "north"], {
      ar: "أحسن شواطئ الشمال: خليج تمودة (المضيق، الفنيدق، كابو نيكرو)، مرتيل، واد لاو، أشقار ورأس سبارطيل فطنجة، أصيلة، كيمادو وكالا بونيطا فالحسيمة، كالا إيريس، والسعيدية.",
      fr: "Plages du Nord : Tamuda Bay (M'diq, Fnideq, Cabo Negro), Martil, Oued Laou, Achakar et Cap Spartel à Tanger, Asilah, Quemado et Cala Bonita à Al Hoceima, Cala Iris et Saïdia.",
      en: "Northern beaches: Tamuda Bay (M'diq, Fnideq, Cabo Negro), Martil, Oued Laou, Achakar and Cap Spartel in Tangier, Asilah, Quemado and Cala Bonita in Al Hoceima, Cala Iris and Saïdia."
    }, [["/discover/#beaches", { ar: "شواطئ الشمال", fr: "Plages du Nord", en: "Northern beaches" }]]],
    [["ماكلة", "اكل", "أكل", "طبخ", "طاجين", "كسكس", "بسطيلة", "مطعم", "مطاعم", "cuisine", "manger", "restaurant", "food", "eat", "tagine", "couscous"], {
      ar: "الماكلة المغربية: الكسكس (تراث لامادي لليونسكو)، الطاجين، البسطيلة الفاسية، الطنجية المراكشية، الرفيسة، الحريرة، المدفونة فالريصاني والكرانطيطا فوجدة. وتقدر تلقى مطاعم فالسوق.",
      fr: "Cuisine marocaine : couscous (patrimoine UNESCO), tajine, pastilla de Fès, tanjia de Marrakech, rfissa, harira, medfouna de Rissani, karantita d'Oujda. Restaurants disponibles dans le marché.",
      en: "Moroccan food: couscous (UNESCO heritage), tagine, Fès pastilla, Marrakech tanjia, rfissa, harira, Rissani medfouna and Oujda karantita. Find restaurants in the market."
    }, [["/discover/#food", { ar: "الماكلة", fr: "Cuisine", en: "Food" }], ["/market/?cat=restaurants" + (M ? "&lang=" + LANG : ""), { ar: "مطاعم", fr: "Restaurants", en: "Restaurants" }]]],
    [["صناعة", "تقليدية", "زربية", "زرابي", "فخار", "زليج", "جلد", "قفطان", "artisanat", "tapis", "poterie", "craft", "carpet", "pottery"], {
      ar: "الصناعة التقليدية: الزليج (فاس، مكناس، تطوان)، فخار آسفي وفاس، الزرابي الأمازيغية والرباطية، الجلد والبلغة، خشب العرعار فالصويرة، التكفيت فمكناس، والفضة فتيزنيت.",
      fr: "Artisanat : zellige (Fès, Meknès, Tétouan), poterie de Safi et Fès, tapis amazighs et de Rabat, cuir et babouches, thuya d'Essaouira, damasquinerie de Meknès, argent de Tiznit.",
      en: "Crafts: zellige (Fès, Meknès, Tétouan), Safi and Fès pottery, Amazigh and Rabat carpets, leather and babouches, Essaouira thuya wood, Meknès damascening, Tiznit silver."
    }, [["/discover/#crafts", { ar: "الصناعة", fr: "Artisanat", en: "Crafts" }], ["/market/?cat=crafts" + (M ? "&lang=" + LANG : ""), { ar: "اشري", fr: "Acheter", en: "Shop" }]]],
    [["عقار", "دار", "شقة", "كراء", "ارض", "أرض", "رسم عقاري", "immobilier", "appartement", "maison", "location", "terrain", "real estate", "apartment", "house", "rent", "land"], {
      ar: "فالعقار كنعاونوك تقلب على دار ولا شقة ولا أرض، مع فحص الوثائق والرسم العقاري قبل أي معاملة، ومرافقة حتى الموثق. تقدر تشوف العروض فالسوق ولا تتواصل مع المستشار.",
      fr: "Immobilier : recherche de maison, appartement ou terrain, avec vérification des documents et du titre foncier avant toute transaction, et accompagnement jusqu'au notaire.",
      en: "Real estate: find a house, flat or land, with document and land-title checks before any deal, and support up to the notary."
    }, [["/market/?cat=realestate" + (M ? "&lang=" + LANG : ""), { ar: "عقارات", fr: "Immobilier", en: "Real estate" }]]],
    [["سيارة", "طوموبيل", "موطور", "voiture", "auto", "moto", "car", "motorbike"], {
      ar: "سوق السيارات: من مول الطوموبيل للمشتري مباشرة بلا سمسرة، مع مراجعة الوثائق والكارط گريز ونموذج عقد بيع.",
      fr: "Voitures : du propriétaire à l'acheteur sans intermédiaire, avec vérification des papiers et modèle de contrat de vente.",
      en: "Cars: owner to buyer with no brokers, with paperwork checks and a sale contract template."
    }, [["/market/?cat=cars" + (M ? "&lang=" + LANG : ""), { ar: "سيارات", fr: "Voitures", en: "Cars" }]]],
    [["ارث", "إرث", "ورث", "تركة", "مدونة", "héritage", "succession", "inheritance"], {
      ar: "الإرث كيتحسب حسب مدونة الأسرة على حسب الورثة (الزوج/الزوجة، الأبناء، الوالدين...). صيفط لينا لائحة الورثة فواتساب ونعطيوك تقدير الأنصبة. للتوثيق الرسمي خاص العدول أو الموثق.",
      fr: "L'héritage se calcule selon la Moudawana en fonction des héritiers. Envoyez-nous la liste sur WhatsApp pour une estimation ; l'acte officiel se fait chez les adouls ou le notaire.",
      en: "Inheritance is calculated under the Moudawana based on the heirs. Send us the list on WhatsApp for an estimate; official deeds go through adouls or a notary."
    }, []],
    [["عقد", "قانون", "محامي", "موثق", "قانوني", "contrat", "juridique", "avocat", "notaire", "contract", "legal", "lawyer", "notary"], {
      ar: "كنوفرو مسودات عقود (كراء، بيع، شراكة، عقد تجاري) ومعلومات قانونية حسب القانون المغربي. هادي معلومات استرشادية، والتوثيق الرسمي كيكون عند الموثق ولا المحامي.",
      fr: "Nous proposons des modèles de contrats (bail, vente, association, commercial) et des informations selon le droit marocain, à titre indicatif ; l'officialisation se fait chez le notaire ou l'avocat.",
      en: "We provide contract drafts (rent, sale, partnership, commercial) and guidance based on Moroccan law; official signing goes through a notary or lawyer."
    }, [["/smart-commercial-contract.md", { ar: "نموذج عقد", fr: "Modèle", en: "Template" }]]],
    [["تسجيل", "نتسجل", "عضوية", "حساب", "inscription", "membre", "compte", "sign up", "register", "member", "account"], {
      ar: "التسجيل بالمجان: دخل لقسم \"سجّل عضوية متميزة\" فالصفحة الرئيسية، كتب سميتك والإيميل (والهاتف إلا بغيتي)، وغادي نتواصلو معاك بالعروض الجديدة.",
      fr: "L'inscription est gratuite : section « adhésion premium » sur l'accueil, avec nom et e-mail (téléphone facultatif).",
      en: "Signing up is free: use the premium membership section on the home page with your name and email (phone optional)."
    }, [[HOME + "#join", { ar: "سجل دابا", fr: "S'inscrire", en: "Sign up" }]]],
    [["فندق", "رياض", "مبيت", "hôtel", "riad", "hotel", "stay"], {
      ar: "فالسوق كاين قسم الفنادق والرياض وكراء العطل، وفصفحة اكتشف المغرب كل مدينة فيها زر \"فنادق ورياض\".",
      fr: "Le marché a une catégorie hôtels, riads et locations de vacances ; chaque ville du guide a un bouton « hôtels ».",
      en: "The market has hotels, riads and holiday rentals, and each city in the guide has a hotels button."
    }, [["/market/?cat=hotels" + (M ? "&lang=" + LANG : ""), { ar: "فنادق", fr: "Hôtels", en: "Hotels" }]]],
    [["لغة", "ترجمة", "فرنسية", "انجليزية", "langue", "traduction", "language", "translate"], {
      ar: "التطبيق بالعربية والفرنسية والإنجليزية، وأكثر من 60 لغة أخرى من زر الكرة الأرضية فالأعلى.",
      fr: "L'app est en arabe, français et anglais, et plus de 60 autres langues via le globe en haut.",
      en: "The app is in Arabic, French and English, plus 60+ languages via the globe button at the top."
    }, []],
    [["معطيات", "خصوصية", "امان", "أمان", "données", "confidentialité", "privacy", "data", "safe"], {
      ar: "معطياتك محمية حسب القانون 09.08، وما كنشاركوهاش مع حتى طرف ثالث.",
      fr: "Vos données sont protégées selon la loi 09.08 et ne sont jamais partagées.",
      en: "Your data is protected under Moroccan law 09.08 and never shared with third parties."
    }, []],
    [["ثمن", "فلوس", "مجان", "عمولة", "prix", "gratuit", "commission", "price", "free", "fee"], {
      ar: "نشر الإعلانات بالمجان وبلا عمولة على البيع، والتواصل مباشر بين البائع والمشتري.",
      fr: "La publication est gratuite et sans commission ; contact direct entre vendeur et acheteur.",
      en: "Posting is free with no sales commission; buyers and sellers talk directly."
    }, []],
    [["تواصل", "هاتف", "واتساب", "contact", "téléphone", "whatsapp", "phone", "call"], {
      ar: "تقدر تتواصل معنا فواتساب على +212 660 603 527.",
      fr: "Contactez-nous sur WhatsApp au +212 660 603 527.",
      en: "Reach us on WhatsApp at +212 660 603 527."
    }, []]
  ];
  var CITIES = [
    [["طنجة", "tanger", "tangier"], "طنجة / Tanger", "القصبة، مغارة هرقل، رأس سبارطيل · الحوت والبيصارة · شاطئ أشقار", "Tanger"],
    [["تطوان", "tetouan", "tétouan"], "تطوان / Tétouan", "مدينة عتيقة تراث عالمي، طابع أندلسي · مرتيل، المضيق، كابو نيكرو", "Tétouan"],
    [["شفشاون", "chefchaouen", "chaouen"], "شفشاون / Chefchaouen", "المدينة الزرقاء وشلالات أقشور · جبن الماعز · الصوف اليدوي", "Chefchaouen"],
    [["الحسيمة", "hoceima"], "الحسيمة / Al Hoceima", "المنتزه الوطني · كيمادو وكالا بونيطا · المأكولات البحرية", "Al Hoceima"],
    [["فاس", "fes", "fès", "fez"], "فاس / Fès", "القرويين، باب بوجلود، دار الدباغة · البسطيلة · الفخار الأزرق والجلد", "Fès"],
    [["مكناس", "meknes", "meknès"], "مكناس / Meknès", "باب منصور ووليلي · الزيتون · التكفيت", "Meknès"],
    [["الرباط", "rabat"], "الرباط / Rabat", "صومعة حسان، قصبة الوداية، شالة · الزربية الرباطية", "Rabat"],
    [["البيضاء", "كازا", "casablanca", "casa"], "الدار البيضاء / Casablanca", "مسجد الحسن الثاني وكورنيش عين الذياب · المأكولات البحرية", "Casablanca"],
    [["مراكش", "marrakech", "marrakesh"], "مراكش / Marrakech", "جامع الفنا، الكتبية، ماجوريل · الطنجية · الجلد والفوانيس والزرابي", "Marrakech"],
    [["الصويرة", "essaouira"], "الصويرة / Essaouira", "الأسوار والميناء ومهرجان كناوة · السردين · خشب العرعار", "Essaouira"],
    [["اكادير", "أكادير", "agadir", "تغازوت", "taghazout"], "أكادير / Agadir", "الكورنيش وتغازوت والسيرف · أملو وأركان", "Agadir"],
    [["ورزازات", "ouarzazate"], "ورزازات / Ouarzazate", "آيت بن حدو واستوديوهات السينما · الزرابي الأمازيغية", "Ouarzazate"],
    [["مرزوكة", "merzouga", "صحراء", "sahara", "désert", "desert"], "مرزوكة / Merzouga", "كثبان عرق الشبي · المدفونة فالريصاني · المخيمات", "Merzouga"],
    [["الداخلة", "dakhla"], "الداخلة / Dakhla", "البحيرة والكايت سيرف · المحار", "Dakhla"],
    [["آسفي", "اسفي", "safi"], "آسفي / Safi", "تلة الخزافين وقصر البحر · عاصمة الفخار · السردين", "Safi"],
    [["الجديدة", "jadida"], "الجديدة / El Jadida", "الحي البرتغالي والصهريج · شواطئ", "El Jadida"],
    [["افران", "إفران", "ifrane"], "إفران / Ifrane", "سويسرا المغرب، غابات الأرز", "Ifrane"],
    [["وجدة", "oujda"], "وجدة / Oujda", "الموسيقى الغرناطية · الكرانطيطا", "Oujda"],
    [["السعيدية", "saidia", "saïdia"], "السعيدية / Saïdia", "الجوهرة الزرقاء على المتوسط", "Saïdia"],
    [["أصيلة", "اصيلة", "asilah"], "أصيلة / Asilah", "الأسوار والجداريات · شاطئ باراديس", "Asilah"],
    [["الناظور", "nador"], "الناظور / Nador", "بحيرة مارتشيكا · رأس الماء", "Nador"]
  ];
  function norm(s) { return " " + String(s).toLowerCase().replace(/[\u064B-\u0652\u0640]/g, "").replace(/[أإآ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي") + " "; }
  function local(q) {
    var n = norm(q);
    for (var i = 0; i < CITIES.length; i++) {
      var c = CITIES[i];
      if (c[0].some(function (k) { return n.indexOf(norm(k).trim()) >= 0; })) {
        var m = encodeURIComponent(c[3]), lq = M ? "&lang=" + LANG : "";
        var intro = { ar: "", fr: "En bref : ", en: "In short: " }[LANG];
        return { text: c[1] + "\n" + intro + c[2], links: [["/discover/", { ar: "الدليل الكامل", fr: "Guide", en: "Guide" }], ["/market/?cat=hotels&city=" + m + lq, { ar: "فنادق", fr: "Hôtels", en: "Hotels" }], ["/market/?cat=restaurants&city=" + m + lq, { ar: "مطاعم", fr: "Restaurants", en: "Restaurants" }]] };
      }
    }
    var best = null, score = 0;
    KB.forEach(function (e) {
      var s = 0; e[0].forEach(function (k) { if (n.indexOf(norm(k).trim()) >= 0) s += k.length > 4 ? 2 : 1; });
      if (s > score) { score = s; best = e; }
    });
    if (/^\s*(سلام|السلام|مرحبا|اهلا|salut|bonjour|hello|hi|hey)\b/i.test(q)) return { text: T.hi, links: [] };
    if (!best) return null;
    return { text: best[1][LANG], links: best[2] };
  }

  var css = ".mora-ai-btn{position:fixed;bottom:20px;" + (RTL ? "left" : "right") + ":20px;z-index:70;width:60px;height:60px;border-radius:50%;border:0;cursor:pointer;color:#fff;font-size:1.5rem;display:grid;place-items:center;background:linear-gradient(135deg,#e8b931,#c9901a);box-shadow:0 10px 26px -6px rgba(201,144,26,.7)}" +
    ".mora-ai-btn:after{content:'';position:absolute;inset:-4px;border-radius:50%;border:2px solid rgba(232,185,49,.6);animation:moraPulse 2.2s infinite}" +
    "@keyframes moraPulse{0%{transform:scale(.95);opacity:1}100%{transform:scale(1.3);opacity:0}}" +
    ".mora-ai{position:fixed;bottom:92px;" + (RTL ? "left" : "right") + ":16px;z-index:71;width:min(380px,calc(100vw - 32px));height:min(560px,calc(100vh - 120px));background:#fff;border-radius:22px;box-shadow:0 24px 60px -12px rgba(15,23,42,.35);display:none;flex-direction:column;overflow:hidden;font-family:'Cairo',Tahoma,sans-serif;direction:" + (RTL ? "rtl" : "ltr") + "}" +
    ".mora-ai.open{display:flex}.mora-ai header{position:static;background:linear-gradient(135deg,#0f4c2a,#1a7a43);color:#fff;padding:14px 16px;display:flex;align-items:center;gap:10px}" +
    ".mora-ai header .av{width:40px;height:40px;border-radius:12px;background:#e8b931;color:#0f4c2a;display:grid;place-items:center;font-size:1.2rem}" +
    ".mora-ai header b{display:block;line-height:1.2}.mora-ai header small{opacity:.85;font-size:.78rem}.mora-ai header button{margin-inline-start:auto;background:none;border:0;color:#fff;font-size:1.2rem;cursor:pointer}" +
    ".mora-ai .log{flex:1;overflow-y:auto;padding:14px;background:#f6f8f7;display:flex;flex-direction:column;gap:8px}" +
    ".mora-ai .m{max-width:85%;padding:9px 13px;border-radius:16px;font-size:.93rem;line-height:1.6;white-space:pre-line;word-wrap:break-word}" +
    ".mora-ai .bot{background:#fff;border:1px solid #e5e9ec;align-self:flex-start;border-start-start-radius:4px}.mora-ai .me{background:#0f4c2a;color:#fff;align-self:flex-end;border-start-end-radius:4px}" +
    ".mora-ai .lk{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.mora-ai .lk a{font-size:.8rem;font-weight:700;text-decoration:none;color:#0f4c2a;background:#ecfdf3;border:1px solid #b7ebc8;border-radius:999px;padding:3px 10px}" +
    ".mora-ai .chips{display:flex;gap:6px;overflow-x:auto;padding:8px 12px;border-top:1px solid #e5e9ec;background:#fff}.mora-ai .chips button{flex:0 0 auto;border:1px solid #e5e9ec;background:#fff;border-radius:999px;padding:5px 12px;font:inherit;font-size:.82rem;cursor:pointer}" +
    ".mora-ai form{display:flex;gap:8px;padding:10px 12px;border-top:1px solid #e5e9ec;background:#fff}.mora-ai input{flex:1;border:1px solid #e5e9ec;border-radius:12px;padding:10px 12px;font:inherit;outline:none}.mora-ai input:focus{border-color:#1a7a43}" +
    ".mora-ai form button{border:0;border-radius:12px;background:#0f4c2a;color:#fff;padding:0 14px;cursor:pointer;font-size:1rem}" +
    ".mora-ai .wa{display:block;text-align:center;font-size:.8rem;padding:6px;color:#128c4a;text-decoration:none;font-weight:700;background:#fff}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  var btn = document.createElement("button"); btn.className = "mora-ai-btn"; btn.setAttribute("aria-label", T.title); btn.innerHTML = '<i class="fas fa-robot"></i>';
  var box = document.createElement("div"); box.className = "mora-ai notranslate"; box.setAttribute("translate", "no");
  box.innerHTML = '<header><span class="av"><i class="fas fa-robot"></i></span><span><b>' + T.title + '</b><small>' + T.sub + '</small></span><button type="button" aria-label="x"><i class="fas fa-xmark"></i></button></header>' +
    '<div class="log"></div><div class="chips"></div><form><input type="text" maxlength="500" placeholder="' + T.ph + '" aria-label="' + T.ph + '"><button type="submit" aria-label="' + T.send + '"><i class="fas fa-paper-plane"></i></button></form>' +
    '<a class="wa" target="_blank" rel="noopener" href="' + WA + encodeURIComponent("سلام Morocco Everything") + '"><i class="fab fa-whatsapp"></i> ' + T.wa + '</a>';
  document.body.appendChild(btn); document.body.appendChild(box);
  var log = box.querySelector(".log"), input = box.querySelector("input"), hist = [];

  function esc(s) { return String(s).replace(/[&<>"']/g, function (m) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]; }); }
  function add(role, text, links) {
    var d = document.createElement("div"); d.className = "m " + (role === "me" ? "me" : "bot");
    d.innerHTML = esc(text).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>") + (links && links.length ? '<div class="lk">' + links.map(function (l) { return '<a href="' + esc(l[0]) + '">' + esc(l[1][LANG]) + "</a>"; }).join("") + "</div>" : "");
    log.appendChild(d); log.scrollTop = log.scrollHeight; return d;
  }
  function ask(q) {
    q = q.trim(); if (!q) return;
    add("me", q); hist.push({ role: "user", text: q }); input.value = "";
    var tp = add("bot", T.typing); tp.style.opacity = ".6";
    var loc = local(q);
    var done = function (text, links) { tp.remove(); add("bot", text, links); hist.push({ role: "bot", text: text }); };
    var ctl = window.AbortController ? new AbortController() : null;
    var to = setTimeout(function () { if (ctl) ctl.abort(); }, 15000);
    fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ messages: hist, lang: LANG }), signal: ctl ? ctl.signal : undefined })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) { clearTimeout(to); if (j && j.reply) done((j.agentName ? "【" + j.agentName + "】\n" : "") + j.reply, loc ? loc.links : []); else done(loc ? loc.text : T.unk, loc ? loc.links : []); })
      .catch(function () { clearTimeout(to); done(loc ? loc.text : T.unk, loc ? loc.links : []); });
  }
  box.querySelector(".chips").innerHTML = T.chips.map(function (c) { return "<button type=\"button\">" + esc(c) + "</button>"; }).join("");
  box.querySelector(".chips").addEventListener("click", function (e) { var b = e.target.closest("button"); if (b) ask(b.textContent); });
  box.querySelector("form").addEventListener("submit", function (e) { e.preventDefault(); ask(input.value); });
  box.querySelector("header button").addEventListener("click", function () { box.classList.remove("open"); });
  window.MoraAssistant = { open: function () { if (!box.classList.contains("open")) btn.click(); } };
  if (location.hash === "#assistant") setTimeout(function () { window.MoraAssistant.open(); }, 300);
  btn.addEventListener("click", function () {
    var o = box.classList.toggle("open");
    if (o && !log.children.length) add("bot", T.hi);
    if (o) setTimeout(function () { input.focus(); }, 50);
  });
})();
