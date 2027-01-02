#!/usr/bin/env python3
"""Builds the three home pages (/, /fr/, /en/) from one template.
Edit texts in T below, then run: python3 tools/build_home.py
The <head> meta of each existing page is kept (everything before <style>)."""
import re, json, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

CITIES = [("marrakech", "مراكش", "Marrakech", "city-marrakech"),
          ("fes", "فاس", "Fès", "city-fes"),
          ("chefchaouen", "شفشاون", "Chefchaouen", "city-chefchaouen"),
          ("essaouira", "الصويرة", "Essaouira", "city-essaouira"),
          ("agadir", "أكادير", "Agadir", "city-agadir"),
          ("merzouga", "مرزوكة", "Merzouga", "city-merzouga"),
          ("tanger", "طنجة", "Tanger", "city-tanger"),
          ("casablanca", "الدار البيضاء", "Casablanca", "city-casablanca"),
          ("rabat", "الرباط", "Rabat", "city-rabat"),
          ("tetouan", "تطوان", "Tétouan", "city-tetouan"),
          ("meknes", "مكناس", "Meknès", "city-meknes"),
          ("ouarzazate", "ورزازات", "Ouarzazate", "city-ouarzazate"),
          ("dakhla", "الداخلة", "Dakhla", "city-dakhla"),
          ("safi", "آسفي", "Safi", "city-safi"),
          ("eljadida", "الجديدة", "El Jadida", "city-eljadida"),
          ("asilah", "أصيلة", "Asilah", "city-asilah"),
          ("alhoceima", "الحسيمة", "Al Hoceima", "city-alhoceima"),
          ("ifrane", "إفران", "Ifrane", "city-ifrane"),
          ("oujda", "وجدة", "Oujda", "city-oujda"),
          ("nador", "الناظور", "Nador", "city-nador"),
          ("saidia", "السعيدية", "Saïdia", "city-saidia")]

CHIPS = [("realestate", "fa-house-chimney"), ("cars", "fa-car-side"), ("hotels", "fa-hotel"), ("restaurants", "fa-utensils"),
         ("crafts", "fa-gem"), ("tourism", "fa-mountain-sun"), ("phones", "fa-mobile-screen"), ("services", "fa-handshake")]

MCATS = [('realestate', 'fa-house-chimney', 'عقارات', 'Immobilier', 'Real estate'), ('cars', 'fa-car-side', 'سيارات', 'Voitures', 'Cars'), ('bikes', 'fa-motorcycle', 'دراجات ومواتر', 'Motos et vélos', 'Motorbikes & bikes'), ('restaurants', 'fa-utensils', 'مطاعم', 'Restaurants', 'Restaurants'), ('hotels', 'fa-hotel', 'فنادق وإقامات', 'Hôtels et hébergements', 'Hotels & stays'), ('tourism', 'fa-mountain-sun', 'مزارات وسياحة', 'Sites et tourisme', 'Sights & tourism'), ('nightlife', 'fa-champagne-glasses', 'ملاهي وسهرات', 'Vie nocturne', 'Nightlife'), ('crafts', 'fa-gem', 'صناعة تقليدية', 'Artisanat', 'Moroccan crafts'), ('phones', 'fa-mobile-screen', 'هواتف', 'Téléphones', 'Phones'), ('electronics', 'fa-laptop', 'إلكترونيات وحواسيب', 'Électronique', 'Electronics'), ('appliances', 'fa-blender', 'أجهزة منزلية', 'Électroménager', 'Appliances'), ('home', 'fa-couch', 'أثاث وديكور', 'Meubles et déco', 'Furniture & decor'), ('fashion', 'fa-shirt', 'ملابس وأحذية', 'Mode', 'Fashion'), ('beauty', 'fa-spa', 'تجميل وعناية', 'Beauté', 'Beauty'), ('kids', 'fa-baby', 'أطفال ورضع', 'Enfants', 'Kids & baby'), ('sports', 'fa-futbol', 'رياضة وترفيه', 'Sport et loisirs', 'Sports & leisure'), ('food', 'fa-jar', 'منتوجات محلية', 'Produits du terroir', 'Local products'), ('agri', 'fa-tractor', 'فلاحة', 'Agriculture', 'Agriculture'), ('animals', 'fa-paw', 'حيوانات', 'Animaux', 'Animals'), ('tools', 'fa-screwdriver-wrench', 'معدات وأدوات', 'Matériel et outils', 'Tools & equipment'), ('books', 'fa-book', 'كتب وتعليم', 'Livres et cours', 'Books & learning'), ('health', 'fa-hospital', 'صحة: مصحات، صيدليات ومختبرات', 'Santé : cliniques, pharmacies, labos', 'Health: clinics, pharmacies, labs'), ('services', 'fa-handshake', 'خدمات', 'Services', 'Services'), ('jobs', 'fa-briefcase', 'وظائف', 'Emplois', 'Jobs'), ('other', 'fa-box-open', 'أخرى', 'Autres', 'Other')]
TILES = [("realestate","fa-building","#1f8a55,#0c5a35"),("cars","fa-car-side","#1aa0a8,#0b6470"),("bikes","fa-motorcycle","#3b6fd8,#1c3f95"),
         ("hotels","fa-hotel","#d9a441,#a06d17"),("restaurants","fa-utensils","#d0453f,#8e1b20"),("crafts","fa-gem","#9b5de5,#5a2a9c"),
         ("phones","fa-mobile-screen","#ef7d32,#b24a0c"),("tourism","fa-mountain-sun","#2bb673,#11774a"),("services","fa-handshake","#5b6b7f,#2f3a48")]
HX = {"ar": dict(buy="قول شنو بغيتي تشري", allc="كل الفئات", allv="كل المدن", tags="منصة ذكية • مباشر • بلا وسيط", h="سوق كل شيء", l="بيع واشري أي حاجة فالمغرب، مباشرة وبلا وسيط.", sell="بيع منتوج", ph="قلب على أي منتوج، خدمة أو سيارة..."),
      "fr": dict(buy="Dites ce que vous cherchez", allc="Toutes les catégories", allv="Toutes les villes", tags="Plateforme intelligente • Direct • Sans intermédiaire", h="Le marché de tout", l="Achetez et vendez tout au Maroc, en direct et sans intermédiaire.", sell="Vendre un produit", ph="Cherchez un produit, un service ou une voiture..."),
      "en": dict(buy="Tell us what you want to buy", allc="All categories", allv="All cities", tags="Smart platform • Direct • No middlemen", h="The market for everything", l="Buy and sell anything in Morocco, directly with no middlemen.", sell="Sell an item", ph="Search any product, service or car...")}

EMP = {"ar": [("fa-camera", "بيع بالصورة فثانيتين", "صوّر المنتوج والذكاء الاصطناعي يعمر الإعلان.", "/market/#sell"), ("fa-hand-holding-heart", "قول شنو بغيتي تشري", "نشر طلبك والبائعين يصيفطو ليك عروضهم.", "/market/#buy"), ("fa-store", "سجل محلك مجاناً", "مطعم، فندق، صيدلية أو خدمة فمدينتك.", "/discover/")],
       "fr": [("fa-camera", "Vendez en une photo", "Prenez une photo, l'IA rédige l'annonce.", "/market/?lang=fr#sell"), ("fa-hand-holding-heart", "Dites ce que vous cherchez", "Publiez votre demande, les vendeurs vous font des offres.", "/market/?lang=fr#buy"), ("fa-store", "Inscrivez votre commerce", "Restaurant, hôtel, pharmacie ou service dans votre ville.", "/discover/")],
       "en": [("fa-camera", "Sell with one photo", "Snap a photo and AI writes the ad.", "/market/?lang=en#sell"), ("fa-hand-holding-heart", "Tell us what you want", "Post a request and sellers send you offers.", "/market/?lang=en#buy"), ("fa-store", "List your business free", "Restaurant, hotel, pharmacy or service in your city.", "/discover/")]}
ASK = {"ar": "سول المساعد الذكي", "fr": "Demandez à l'assistant IA", "en": "Ask the AI assistant"}
ABOUT = {"ar": "من نحن", "fr": "À propos", "en": "About us"}

T = {
 "ar": dict(dir="rtl", path="/", q="", logoSub="كل المغرب فتطبيق واحد",
   nMarket="السوق", nDiscover="اكتشف المغرب", nLegal="القانون", nAsk="المساعد", post="نشر إعلان",
   badge="منصة مغربية · مجانية · بلا سمسرة",
   h1a="بيع، اشري واكتشف", h1b="المغرب فتطبيق واحد",
   lead="سوق مباشر بين الناس، دليل لكل مدينة، ومساعد ذكي يجاوبك على أي سؤال.",
   ph="شنو كتقلب عليه؟ شقة، طوموبيل، رياض فمراكش...", go="قلّب",
   chips=["عقارات", "سيارات", "فنادق ورياض", "مطاعم", "صناعة تقليدية", "جولات", "هواتف", "خدمات"],
   pT="شنو تقدر تدير هنا", pS="ثلاثة أبواب، وكل واحد واضح",
   p1h="السوق", p1="بيع واشري أي حاجة فالمغرب: عقار، طوموبيل، حرفة، خدمة. النشر مجاني وكيتراجع قبل ما يبان.", p1a="دخل للسوق",
   p2h="اكتشف المغرب", p2="21 مدينة بمعالمها وماكلتها وصناعتها، شواطئ الشمال، وروابط مباشرة للفنادق والمطاعم.", p2a="اكتشف المدن",
   p3h="المساعد والقانون", p3="مساعد ذكي 24/24 بالدارجة والفرنسية والإنجليزية، ونماذج عقود ومعلومات قانونية مغربية.", p3a="سول المساعد",
   adsT="آخر الإعلانات", adsAll="شوف الكل", adsEmptyH="كن أول من ينشر", adsEmpty="السوق جديد، ونشر إعلانك دابا باش يبان هنا قدام الزوار.",
   sell="للبيع", buy="مطلوب",
   cT="مدن تستاهل الزيارة", cAll="كل المدن",
   vT="المغرب كامل", vT2="ف 44 ثانية", vP="مدن، شواطئ، ماكلة، صناعة تقليدية، وسوق كامل بلا سمسرة.",
   hT="كيفاش كيخدم", h1h="نشر بالمجان", h1p="عنوان، ثمن، مدينة وتصاور. دقيقة وحدة.", h2h="كنراجعو", h2p="كل إعلان كيتشاف قبل ما ينشر، وكاين زر تبليغ.", h3h="تواصل مباشر", h3p="المشتري كيتاصل بالبائع فواتساب، بلا وسيط.",
   lT="أدوات قانونية", lS="معلومات استرشادية مبنية على القانون المغربي",
   l1h="نماذج العقود", l1p="بيع سيارة، كراء، أصل تجاري: عمّر واطبع.", l1a="عرض النموذج",
   l2h="أسئلة قانونية", l2p="أجوبة مختصرة على الأسئلة المتكررة.", l2a="اقرأ",
   l3h="حساب الإرث", l3p="تقدير الأنصبة حسب مدونة الأسرة.", l3a="احسب دابا", l3wa="سلام، بغيت نحسب الإرث. الورثة هما: ...",
   disc="المعلومات القانونية استرشادية، ارجع دائماً لموثق أو محامٍ للتوثيق الرسمي.",
   jT="توصل بالجديد أولاً", jP="سجل بالإيميل وغادي نعلموك بالإعلانات والمدن والخدمات الجديدة.",
   jb=["إعلانات جديدة فمدينتك", "أولوية فالاستشارة", "مكافآت الإحالة"],
   fName="الاسم", fNamePh="مثلاً: محمد أمين", fEmail="البريد الإلكتروني", fPhone="الهاتف", opt="(اختياري)", fInt="مهتم بـ",
   ints=["السوق", "اكتشاف المغرب", "الخدمات القانونية", "كل شيء"], jBtn="سجّلني",
   consent='بالتسجيل، أنت توافق على <a href="/legal/terms/">الشروط والخصوصية</a>.',
   eName="المرجو كتابة الاسم.", eEmail="البريد الإلكتروني غير صحيح.", ePhone="رقم الهاتف غير صحيح.", sending="كنسجلو...",
   ok="مبروك! تسجلتي بنجاح.", ko="ما قدرناش نحفظو دابا، كمل فواتساب.", waMore="واتساب", joinMsg="طلب عضوية",
   faqT="أسئلة شائعة",
   faq=[("واش النشر فالسوق مجاني؟", "إيه، النشر مجاني. كل إعلان كيتراجع قبل ما يبان باش يبقى السوق نقي."),
        ("كيفاش نتواصل مع البائع؟", "من صفحة الإعلان، زر واتساب كيوصلك مباشرة بالبائع بلا وسيط."),
        ("واش العقود ملزمة؟", "النماذج مسودات كتسهل الخدمة، وكتولي ملزمة بعد التوثيق عند موثق أو عدول."),
        ("كيفاش كتحميو معطياتي؟", "كنلتزمو بالقانون 09.08 وما كنشاركوش معطياتك مع حتى طرف ثالث.")],
   fAbout="منصة مغربية كتجمع السوق، دليل المدن والمساعد القانوني فبلاصة وحدة.",
   fApp="المنصة", fLegal="قانوني", fContact="تواصل", fRoad="خارطة الطريق", fPitch="عن المشروع", fCharter="الأدوات القانونية", fPriv="الشروط والخصوصية",
   rights="جميع الحقوق محفوظة", lang="ar"),
 "fr": dict(dir="ltr", path="/fr/", logoSub="Tout le Maroc dans une app",
   nMarket="Marché", nDiscover="Découvrir", nLegal="Juridique", nAsk="Assistant", post="Publier",
   badge="Plateforme marocaine · Gratuite · Sans intermédiaire",
   h1a="Achetez, vendez et découvrez", h1b="le Maroc dans une seule app",
   lead="Un marché entre particuliers, un guide pour chaque ville et un assistant intelligent qui répond à tout.",
   ph="Que cherchez-vous ? Appartement, voiture, riad à Marrakech...", go="Chercher",
   chips=["Immobilier", "Voitures", "Hôtels & riads", "Restaurants", "Artisanat", "Excursions", "Téléphones", "Services"],
   pT="Ce que vous pouvez faire", pS="Trois portes, chacune claire",
   p1h="Le marché", p1="Achetez et vendez tout au Maroc : immobilier, voitures, artisanat, services. Publication gratuite et vérifiée.", p1a="Aller au marché",
   p2h="Découvrir le Maroc", p2="21 villes, leurs monuments, cuisine et artisanat, les plages du Nord et des liens directs vers hôtels et restaurants.", p2a="Voir les villes",
   p3h="Assistant & juridique", p3="Un assistant IA 24h/24 en darija, français et anglais, plus des modèles de contrats et infos juridiques marocaines.", p3a="Demander à l'assistant",
   adsT="Dernières annonces", adsAll="Tout voir", adsEmptyH="Soyez le premier à publier", adsEmpty="Le marché vient d'ouvrir : publiez votre annonce pour apparaître ici.",
   sell="À vendre", buy="Recherché",
   cT="Villes à visiter", cAll="Toutes les villes",
   vT="Tout le Maroc", vT2="en 44 secondes", vP="Villes, plages, cuisine, artisanat et un marché complet sans intermédiaire.",
   hT="Comment ça marche", h1h="Publiez gratuitement", h1p="Titre, prix, ville et photos. Une minute.", h2h="Nous vérifions", h2p="Chaque annonce est vue avant publication, avec un bouton de signalement.", h3h="Contact direct", h3p="L'acheteur contacte le vendeur sur WhatsApp, sans intermédiaire.",
   lT="Outils juridiques", lS="Informations indicatives basées sur le droit marocain",
   l1h="Modèles de contrats", l1p="Vente de voiture, bail, fonds de commerce : remplir et imprimer.", l1a="Voir le modèle",
   l2h="Questions juridiques", l2p="Réponses courtes aux questions fréquentes.", l2a="Lire",
   l3h="Calcul d'héritage", l3p="Estimation des parts selon le Code de la famille.", l3a="Calculer", l3wa="Bonjour, je veux calculer un héritage. Les héritiers sont : ...",
   disc="Les informations juridiques sont indicatives ; consultez toujours un notaire ou un avocat.",
   jT="Soyez informé en premier", jP="Inscrivez-vous avec votre e-mail pour recevoir les nouvelles annonces, villes et services.",
   jb=["Nouvelles annonces dans votre ville", "Priorité pour les consultations", "Récompenses de parrainage"],
   fName="Nom", fNamePh="Ex. : Mohammed Amine", fEmail="E-mail", fPhone="Téléphone", opt="(facultatif)", fInt="Intéressé par",
   ints=["Le marché", "Découvrir le Maroc", "Services juridiques", "Tout"], jBtn="M'inscrire",
   consent='En vous inscrivant, vous acceptez les <a href="/legal/terms/">conditions et la confidentialité</a>.',
   eName="Veuillez indiquer votre nom.", eEmail="E-mail invalide.", ePhone="Numéro invalide.", sending="Inscription...",
   ok="Bravo ! Inscription réussie.", ko="Enregistrement impossible, continuez sur WhatsApp.", waMore="WhatsApp", joinMsg="Demande d'adhésion",
   faqT="Questions fréquentes",
   faq=[("La publication est-elle gratuite ?", "Oui. Chaque annonce est vérifiée avant d'apparaître pour garder un marché propre."),
        ("Comment contacter le vendeur ?", "Depuis l'annonce, le bouton WhatsApp vous met en contact direct avec le vendeur."),
        ("Les contrats sont-ils contraignants ?", "Ce sont des projets ; ils deviennent contraignants après légalisation chez un notaire ou des adouls."),
        ("Comment protégez-vous mes données ?", "Nous respectons la loi 09-08 et ne partageons vos données avec aucun tiers.")],
   fAbout="Plateforme marocaine qui réunit le marché, le guide des villes et l'assistant juridique.",
   fApp="Plateforme", fLegal="Juridique", fContact="Contact", fRoad="Feuille de route", fPitch="À propos", fCharter="Outils juridiques", fPriv="Conditions et confidentialité",
   rights="Tous droits réservés", lang="fr"),
 "en": dict(dir="ltr", path="/en/", logoSub="All of Morocco in one app",
   nMarket="Market", nDiscover="Discover", nLegal="Legal", nAsk="Assistant", post="Post an ad",
   badge="Moroccan platform · Free · No brokers",
   h1a="Buy, sell and discover", h1b="Morocco in one app",
   lead="A person-to-person market, a guide to every city, and a smart assistant that answers anything.",
   ph="What are you looking for? Apartment, car, riad in Marrakech...", go="Search",
   chips=["Real estate", "Cars", "Hotels & riads", "Restaurants", "Crafts", "Tours", "Phones", "Services"],
   pT="What you can do here", pS="Three doors, each one clear",
   p1h="The market", p1="Buy and sell anything in Morocco: property, cars, crafts, services. Posting is free and reviewed.", p1a="Go to the market",
   p2h="Discover Morocco", p2="21 cities with their landmarks, food and crafts, northern beaches, and direct links to hotels and restaurants.", p2a="Explore cities",
   p3h="Assistant & legal", p3="A 24/7 AI assistant in Darija, French and English, plus contract templates and Moroccan legal info.", p3a="Ask the assistant",
   adsT="Latest ads", adsAll="See all", adsEmptyH="Be the first to post", adsEmpty="The market just opened: post your ad and it will show here.",
   sell="For sale", buy="Wanted",
   cT="Cities worth the trip", cAll="All cities",
   vT="All of Morocco", vT2="in 44 seconds", vP="Cities, beaches, food, crafts, and a full market with no brokers.",
   hT="How it works", h1h="Post for free", h1p="Title, price, city and photos. One minute.", h2h="We review", h2p="Every ad is checked before it goes live, with a report button.", h3h="Direct contact", h3p="Buyers reach sellers on WhatsApp, no middleman.",
   lT="Legal tools", lS="Guidance based on Moroccan law",
   l1h="Contract templates", l1p="Car sale, lease, business sale: fill in and print.", l1a="View template",
   l2h="Legal questions", l2p="Short answers to common questions.", l2a="Read",
   l3h="Inheritance calculator", l3p="Share estimates under the Family Code.", l3a="Calculate", l3wa="Hello, I want to calculate an inheritance. The heirs are: ...",
   disc="Legal information is for guidance only; always consult a notary or lawyer.",
   jT="Hear about it first", jP="Sign up with your email to get new ads, cities and services.",
   jb=["New ads in your city", "Priority consultations", "Referral rewards"],
   fName="Name", fNamePh="e.g. Mohammed Amine", fEmail="Email", fPhone="Phone", opt="(optional)", fInt="Interested in",
   ints=["The market", "Discovering Morocco", "Legal services", "Everything"], jBtn="Sign me up",
   consent='By signing up, you agree to the <a href="/legal/terms/">terms and privacy policy</a>.',
   eName="Please enter your name.", eEmail="Invalid email.", ePhone="Invalid phone number.", sending="Signing up...",
   ok="Welcome! You're signed up.", ko="Couldn't save right now, continue on WhatsApp.", waMore="WhatsApp", joinMsg="Membership request",
   faqT="FAQ",
   faq=[("Is posting free?", "Yes. Every ad is reviewed before it appears to keep the market clean."),
        ("How do I contact a seller?", "From the ad, the WhatsApp button connects you directly with the seller."),
        ("Are the contracts binding?", "They are drafts; they become binding once authenticated by a notary or adouls."),
        ("How do you protect my data?", "We follow Moroccan law 09-08 and never share your data with third parties.")],
   fAbout="A Moroccan platform bringing the market, a city guide and a legal assistant together.",
   fApp="Platform", fLegal="Legal", fContact="Contact", fRoad="Roadmap", fPitch="About", fCharter="Legal tools", fPriv="Terms and privacy",
   rights="All rights reserved", lang="en"),
}

CSS = r"""
  <style>
    :root{--green:#1e6b5c;--green-2:#2e8b74;--gold:#d9a441;--red:#c0563f;--ink:#1f2937;--muted:#6b7280;--bg:#faf7f2;--line:#ece6dc;--shadow:0 8px 28px rgba(31,41,55,.06)}
    *{box-sizing:border-box} html{scroll-behavior:smooth}
    body{margin:0;font-family:'Cairo',system-ui,-apple-system,'Segoe UI',Tahoma,sans-serif;background:var(--bg);color:var(--ink);line-height:1.7}
    a{color:inherit;text-decoration:none} img{max-width:100%;display:block}
    .wrap{max-width:1140px;margin:0 auto;padding:0 20px}
    header{position:sticky;top:0;z-index:60;background:var(--green);color:#fff}
    .nav{display:flex;align-items:center;justify-content:space-between;height:64px;gap:12px}
    .logo{display:flex;align-items:center;gap:10px;font-weight:900;letter-spacing:.2px;white-space:nowrap}
    .logo img{width:34px;height:34px;border-radius:10px}
    .logo small{display:block;font-size:.68rem;font-weight:600;opacity:.8;letter-spacing:0;line-height:1}
    .nav-r{display:flex;align-items:center;gap:6px}
    .nl{padding:8px 12px;border-radius:10px;font-weight:700;font-size:.95rem;opacity:.92;background:none;border:0;color:inherit;font-family:inherit;cursor:pointer}
    .nl:hover{background:rgba(255,255,255,.1);opacity:1}
    .post{display:inline-flex;gap:8px;align-items:center;background:var(--gold);color:#2a2110;font-weight:800;padding:9px 16px;border-radius:12px;margin-inline-start:6px}
    @media(max-width:820px){.nl{display:none}.post span{display:none}.post{padding:9px 12px}.logo small{display:none}}
    .btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:12px 20px;border-radius:14px;font-weight:800;border:0;cursor:pointer;font-family:inherit;font-size:1rem}
    .btn-primary{background:var(--green);color:#fff} .btn-gold{background:var(--gold);color:#2a2110} .btn-ghost{background:#fff;color:var(--green);border:1px solid var(--line)}
    /* hero */
    .hero{position:relative;color:#fff;padding:64px 0 70px;overflow:hidden}
    .hero:after{content:"";position:absolute;inset:0;background-size:22px 22px;pointer-events:none}
    .hero .wrap{position:relative;z-index:1;text-align:center;max-width:820px}
    .badge{display:inline-flex;gap:8px;align-items:center;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18);padding:6px 14px;border-radius:999px;font-size:.85rem;font-weight:700}
    .hero h1{font-size:clamp(1.9rem,5vw,3.1rem);line-height:1.25;margin:18px 0 12px;font-weight:900}
    .hero h1 span{display:block}
    .hero p{font-size:1.1rem;opacity:.9;margin:0 auto 26px;max-width:620px}
    .search{display:flex;gap:8px;background:#fff;padding:8px;border-radius:18px;box-shadow:0 20px 50px -20px rgba(0,0,0,.45);max-width:680px;margin:0 auto}
    .search i{color:var(--muted);align-self:center;padding:0 10px}
    .search input{flex:1;border:0;outline:0;font:inherit;font-size:1rem;min-width:0;color:var(--ink);background:none}
    .search input:focus{box-shadow:none!important}
    .chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:20px}
    .chips a{display:inline-flex;gap:7px;align-items:center;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18);padding:7px 14px;border-radius:999px;font-weight:700;font-size:.9rem}
    .chips a:hover{background:#fff;color:var(--green)} .chips i{color:#f0c978}
    .chips a:hover i{color:var(--gold)}
    /* sections */
    section.s{padding:64px 0} .sh{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;margin-bottom:24px}
    .sh h2{margin:0;font-size:clamp(1.4rem,3vw,1.9rem);font-weight:900} .sh p{margin:4px 0 0;color:var(--muted)}
    .sh a{color:var(--green);font-weight:800;white-space:nowrap}
    .pillars{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
    .pl{background:#fff;border:1px solid var(--line);border-radius:22px;padding:26px;box-shadow:var(--shadow);display:flex;flex-direction:column;transition:.25s}
    .pl:hover{transform:translateY(-4px);border-color:rgba(46,139,116,.35)}
    .pl .ic{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;color:#fff;font-size:1.4rem;margin-bottom:16px}
    .pl:nth-child(1) .ic{background:linear-gradient(135deg,#2e8b74,#1e6b5c)} .pl:nth-child(2) .ic{background:linear-gradient(135deg,#e2b55a,#c08a2c)} .pl:nth-child(3) .ic{background:linear-gradient(135deg,#d47a5f,#b04e38)}
    .pl h3{margin:0 0 6px;font-size:1.25rem} .pl p{margin:0 0 18px;color:var(--muted);flex:1}
    .pl .go{color:var(--green);font-weight:800;display:inline-flex;gap:8px;align-items:center;background:none;border:0;padding:0;font:inherit;font-weight:800;cursor:pointer;text-align:start}
    [dir=rtl] .go i.fa-arrow-right{transform:scaleX(-1)}
    .ads{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:16px}
    .ad{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden;transition:.2s}
    .ad:hover{transform:translateY(-3px);box-shadow:var(--shadow)}
    .ad .ph{aspect-ratio:4/3;background:#eef2f0;display:grid;place-items:center;color:#9fb3a8;font-size:2rem}
    .ad .ph img{width:100%;height:100%;object-fit:cover}
    .ad .bd{padding:12px 14px} .ad h3{margin:0;font-size:1rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
    .ad .pr{color:var(--green);font-weight:900} .ad .mt{color:var(--muted);font-size:.85rem}
    .pill{display:inline-block;font-size:.72rem;font-weight:800;padding:1px 9px;border-radius:999px;background:rgba(46,139,116,.12);color:var(--green)} .pill.b{background:rgba(192,86,63,.12);color:var(--red)}
    .empty{grid-column:1/-1;background:#fff;border:2px dashed var(--line);border-radius:20px;padding:34px;text-align:center}
    .empty i{font-size:2rem;color:var(--gold)} .empty h3{margin:8px 0 4px} .empty p{color:var(--muted);margin:0 0 16px}
    .cities{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(150px,1fr);grid-template-rows:repeat(2,auto);gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px;-webkit-overflow-scrolling:touch} .cities .ct{scroll-snap-align:start;min-width:150px}
    .ct{position:relative;border-radius:18px;overflow:hidden;aspect-ratio:3/4;background:#ccc center/cover;color:#fff;display:flex;align-items:flex-end;padding:14px;transition:.25s}
    .ct:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 40%,rgba(60,10,12,.82))}
    .ct:hover{transform:translateY(-4px)} .ct b{position:relative;font-size:1.1rem;line-height:1.2} .ct small{display:block;font-weight:600;opacity:.85;font-size:.8rem}
    @media(max-width:900px){.pillars{grid-template-columns:1fr}}
    @media(max-width:520px){.hero{padding:44px 0 50px}section.s{padding:46px 0}}
    .vsec{color:#fff;padding:60px 0}
    .vsec .in{display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center}
    .vsec h2{font-size:clamp(1.6rem,3.5vw,2.3rem);margin:0 0 10px;font-weight:900} .vsec h2 span{color:#f0c978}
    .vsec p{opacity:.9;margin:0 0 22px;font-size:1.05rem}
    .phone{justify-self:center;width:min(270px,70vw);aspect-ratio:9/16;border-radius:34px;padding:9px;background:#0d1f1b;box-shadow:0 30px 60px -25px rgba(0,0,0,.6)}
    .phone video{width:100%;height:100%;object-fit:cover;border-radius:26px;background:#000}
    @media(max-width:820px){.vsec .in{grid-template-columns:1fr;text-align:center}}
    .steps{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;counter-reset:s}
    .st{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px;position:relative}
    .st:before{counter-increment:s;content:counter(s);width:36px;height:36px;border-radius:50%;background:var(--gold);color:#2a2110;font-weight:900;display:grid;place-items:center;margin-bottom:10px}
    .st h4{margin:0 0 4px;font-size:1.1rem} .st p{margin:0;color:var(--muted)}
    .tools{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
    .tl{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px;display:flex;gap:14px;align-items:flex-start}
    .tl>i{width:46px;height:46px;flex:none;border-radius:14px;display:grid;place-items:center;color:#fff;background:linear-gradient(135deg,#4f8fb0,#2f6786)}
    .tl h4{margin:0} .tl p{margin:2px 0 8px;color:var(--muted);font-size:.93rem} .tl a{color:var(--green);font-weight:800}
    .disc{color:var(--muted);font-size:.85rem;margin-top:14px;text-align:center}
    @media(max-width:820px){.steps,.tools{grid-template-columns:1fr}}
    .join{border-radius:26px;color:#fff;padding:34px;display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center}
    .join h2{margin:0 0 8px;font-size:1.7rem} .join p{opacity:.9;margin:0 0 14px}
    .join ul{list-style:none;padding:0;margin:0;display:grid;gap:8px} .join li i{color:#f0c978;margin-inline-end:8px}
    .join form{background:#fff;color:var(--ink);border-radius:20px;padding:20px;display:grid;gap:8px}
    .join label{font-weight:700;font-size:.9rem} .field{width:100%;padding:11px 13px;border:1px solid var(--line);border-radius:12px;font:inherit;background:#fcfbf9}
    .err{color:var(--red);font-weight:700;min-height:0} .okmsg{color:var(--green);font-weight:700} .okmsg a{color:#128c7e;text-decoration:underline}
    .consent{font-size:.8rem;color:var(--muted);margin:0} .consent a{text-decoration:underline}
    @media(max-width:820px){.join{grid-template-columns:1fr;padding:24px}}
    details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px;margin-bottom:10px}
    summary{font-weight:800;cursor:pointer} details p{color:var(--muted);margin:8px 0 0}
    footer{padding:40px 0 30px;margin-top:20px}
    .foot{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:24px}
    .foot h5{color:#fff;margin:0 0 10px;font-size:1rem} .foot a{display:block;padding:3px 0;opacity:.85} .foot a:hover{opacity:1;color:#f0c978}
    .copy{border-top:1px solid rgba(255,255,255,.1);margin-top:26px;padding-top:16px;font-size:.85rem;opacity:.8;text-align:center}
    @media(max-width:720px){.foot{grid-template-columns:1fr 1fr}.foot>div:first-child{grid-column:1/-1}}

    /* dark glass design */
    header .logo span{color:#e8433c} header .logo small{color:#cfe3d8}
    .hero.dk{background:radial-gradient(700px 400px at 90% 0%,rgba(46,170,110,.28),transparent 60%),radial-gradient(600px 380px at 0% 100%,rgba(217,164,65,.14),transparent 60%),linear-gradient(180deg,#0a3a2a,#07231a)!important;padding:46px 0 40px}
    .hero.dk:after{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120' viewBox='0 0 120 120'%3E%3Cg fill='none' stroke='%23d9a441' stroke-opacity='.13' stroke-width='1.2'%3E%3Crect x='30' y='30' width='60' height='60'/%3E%3Crect x='30' y='30' width='60' height='60' transform='rotate(45 60 60)'/%3E%3Ccircle cx='60' cy='60' r='16'/%3E%3Cpath d='M0 60h30M90 60h30M60 0v30M60 90v30'/%3E%3C/g%3E%3C/svg%3E")!important;background-size:120px 120px!important;opacity:1}
    .dh{font-size:clamp(2.2rem,8vw,3.4rem)!important;margin:6px 0 8px!important;text-shadow:0 4px 24px rgba(0,0,0,.35)}
    .hero.dk p{margin-bottom:14px}
    .hero.dk .badge{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.16);font-weight:600}
    .hbtns{display:grid;gap:12px;justify-items:center;margin:22px 0}
    .hbtns a{display:inline-flex;gap:10px;align-items:center;justify-content:center;min-width:240px;padding:14px 26px;border-radius:16px;font-weight:900;font-size:1.1rem}
    .hb-sell{background:linear-gradient(180deg,#f2c766,#d99a2b);color:#2a1d05;box-shadow:0 10px 30px -8px rgba(217,164,65,.7),inset 0 1px 0 rgba(255,255,255,.5)}
    .hb-buy{background:linear-gradient(180deg,#ffffff,#dfe7e3);color:#0b2a1f;box-shadow:0 10px 30px -10px rgba(255,255,255,.35)}
    .gpanel{display:grid;gap:12px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:16px;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);max-width:640px;margin:0 auto}
    .gpanel label{display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);border-radius:14px;padding:0 14px;color:#fff}
    .gpanel label i{color:#f0c978} .gpanel input,.gpanel select{flex:1;min-width:0;background:transparent;border:0;color:#fff;font:inherit;font-size:1rem;padding:14px 0;outline:none}
    .gpanel input::placeholder{color:rgba(255,255,255,.65)} .gpanel select option{color:#111}
    .gsel{display:grid;grid-template-columns:1fr 1fr;gap:12px}
    .gbtn{border:0;border-radius:14px;padding:14px;font-size:1.2rem;color:#fff;cursor:pointer;background:linear-gradient(180deg,#2fb36d,#168a4e);box-shadow:0 8px 24px -10px rgba(47,179,109,.8)}
    .tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:22px auto 0;max-width:640px}
    .tl{background:var(--g);border-radius:18px;padding:18px 8px 14px;display:flex;flex-direction:column;align-items:center;gap:10px;color:#fff;border:1px solid rgba(255,255,255,.18);box-shadow:0 12px 26px -14px rgba(0,0,0,.6),inset 0 1px 0 rgba(255,255,255,.25);transition:.2s}
    .tl:hover{transform:translateY(-3px)} .tl i{font-size:2.2rem;filter:drop-shadow(0 6px 10px rgba(0,0,0,.35))} .tl b{font-size:.95rem}
    @media(max-width:520px){.gsel{grid-template-columns:1fr 1fr}.tl i{font-size:1.9rem}.hbtns a{min-width:0;width:100%}}

    .acts3{display:grid!important;grid-template-columns:repeat(3,1fr);gap:12px;padding:0!important;background:none!important;border:0!important;grid-column:1/-1}
    .ac3{display:flex;flex-direction:column;align-items:flex-start;gap:6px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px;box-shadow:var(--shadow);text-align:start}
    .ac3 i{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;color:#fff;background:linear-gradient(135deg,#0a7a45,#006233);font-size:1.1rem}
    .ac3:nth-child(2) i{background:linear-gradient(135deg,#e0443d,#c1272d)} .ac3:nth-child(3) i{background:linear-gradient(135deg,#e8b24c,#c08a2c)}
    .ac3 small{color:var(--muted)} @media(max-width:720px){.acts3{grid-template-columns:1fr}}
    .hb-ai{display:inline-flex;gap:8px;align-items:center;margin:0 auto 18px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.25);color:#fff;border-radius:999px;padding:9px 18px;font:inherit;font-weight:800;cursor:pointer}
    .hb-ai i{color:#f0c978} .hb-ai span{background:#c1272d;border-radius:6px;padding:0 6px;font-size:.75rem}
  </style>
  <link rel="stylesheet" href="/theme.css">
</head>
"""

def body(t):
    L = t["lang"]; p = t["path"]
    chips = "".join(f'<a href="/market/?cat={c}{"" if L=="ar" else "&lang="+L}"><i class="fas {i}"></i>{E(n)}</a>' for (c, i), n in zip(CHIPS, t["chips"]))
    mq = "" if L == "ar" else f"?lang={L}"
    cities = "".join(f'<a class="ct" href="/discover/{cid}/" style="background-image:url(/discover/img/{img}.webp)"><b>{E(ar if L=="ar" else la)}<small>{E(la if L=="ar" else ar)}</small></b></a>' for cid, ar, la, img in CITIES)
    jb = "".join(f'<li><i class="fas fa-check-circle"></i>{E(x)}</li>' for x in t["jb"])
    ints = "".join(f"<option>{E(x)}</option>" for x in t["ints"])
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    arrow = '<i class="fas fa-arrow-right"></i>'
    J = json.dumps({k: t[k] for k in ["eName", "eEmail", "ePhone", "sending", "ok", "ko", "waMore", "joinMsg", "sell", "buy", "fName", "fEmail", "fPhone", "fInt", "lang"]}, ensure_ascii=False)
    hx = HX[L]
    emp = "".join(f'<a class="ac3" href="{u}"><i class="fas {i}"></i><b>{E(h)}</b><small>{E(d)}</small></a>' for i, h, d, u in EMP[L])
    li = {"ar":2,"fr":3,"en":4}[L]
    catopts = "".join(f'<option value="{c[0]}">{E(c[li])}</option>' for c in MCATS)
    cityopts = "".join(f'<option value="{la}">{E(ar if L=="ar" else la)}</option>' for cid, ar, la, img in sorted(CITIES, key=lambda x: x[1] if L=="ar" else x[2]))
    cn = {c[0]: c[li] for c in MCATS}
    tiles = "".join(f'<a class="tl" style="--g:linear-gradient(145deg,{g})" href="/market/?cat={c}{"" if L=="ar" else "&lang="+L}"><i class="fas {ic}"></i><b>{E(cn.get(c,c))}</b></a>' for c, ic, g in TILES)
    return rf'''<body>
<script src="/welcome.js"></script>
<header>
  <div class="wrap nav">
    <a href="{p}" class="logo"><img src="/icons/icon-192.png" alt="" width="34" height="34"><span>Morocco Everything<small>{E(t["logoSub"])}</small></span></a>
    <div class="nav-r">
      <a class="nl" href="/market/{mq}">{E(t["nMarket"])}</a>
      <a class="nl" href="/discover/">{E(t["nDiscover"])}</a>
      <a class="nl" href="/legal/">{E(t["nLegal"])}</a>
      <button class="nl" type="button" data-assist>{E(t["nAsk"])}</button>
      <a class="post" href="/market/{mq}#sell"><i class="fas fa-plus"></i><span>{E(t["post"])}</span></a>
    </div>
  </div>
</header>

<main id="top">
  <section class="hero dk">
    <div class="wrap">
      <h1 class="dh">{E(hx["h"])}</h1>
      <p>{E(hx["l"])}</p>
      <span class="badge">{E(hx["tags"])}</span>
      <div class="hbtns"><a class="hb-sell" href="/market/{mq}#sell"><i class="fas fa-plus"></i> {E(hx["sell"])}</a><a class="hb-buy" href="/market/{mq}#buy"><i class="fas fa-hand-holding-heart"></i> {E(hx["buy"])}</a></div>
      <button type="button" class="hb-ai" data-assist><i class="fas fa-robot"></i> {E(ASK[L])} <span>AI</span></button>
      <form class="gpanel" role="search" action="/market/" method="get">
        <label class="gq"><i class="fas fa-wand-magic-sparkles"></i><input name="q" type="search" placeholder="{E(hx["ph"])}" aria-label="{E(t["go"])}"></label>
        <div class="gsel"><label><i class="fas fa-table-cells-large"></i><select name="cat" aria-label="{E(hx["allc"])}"><option value="">{E(hx["allc"])}</option>{catopts}</select></label>
        <label><i class="fas fa-location-dot"></i><select name="city" aria-label="{E(hx["allv"])}"><option value="">{E(hx["allv"])}</option>{cityopts}</select></label></div>
        {"" if L=="ar" else f'<input type="hidden" name="lang" value="{L}">'}
        <button class="gbtn" type="submit" aria-label="{E(t["go"])}"><i class="fas fa-magnifying-glass"></i></button>
      </form>
      <div class="tiles">{tiles}</div>
    </div>
  </section>


  <section class="s">
    <div class="wrap">
      <div class="sh"><h2>{E(t["adsT"])}</h2><a href="/market/{mq}">{E(t["adsAll"])} {arrow}</a></div>
      <div class="ads" id="ads"><div class="empty acts3">{emp}</div></div>
    </div>
  </section>

  <section class="s" style="padding-top:0">
    <div class="wrap">
      <div class="sh"><h2>{E(t["cT"])}</h2><a href="/discover/">{E(t["cAll"])} {arrow}</a></div>
      <div class="cities">{cities}</div>
    </div>
  </section>


  <section class="s" id="how">
    <div class="wrap">
      <div class="sh"><h2>{E(t["hT"])}</h2></div>
      <div class="steps">
        <div class="st"><h4>{E(t["h1h"])}</h4><p>{E(t["h1p"])}</p></div>
        <div class="st"><h4>{E(t["h2h"])}</h4><p>{E(t["h2p"])}</p></div>
        <div class="st"><h4>{E(t["h3h"])}</h4><p>{E(t["h3p"])}</p></div>
      </div>
    </div>
  </section>

  <section class="s" id="legal" style="padding-top:0">
    <div class="wrap">
      <div class="sh"><div><h2>{E(t["lT"])}</h2><p>{E(t["lS"])}</p></div></div>
      <div class="tools">
        <div class="tl"><i class="fas fa-file-signature"></i><div><h4>{E(t["l1h"])}</h4><p>{E(t["l1p"])}</p><a href="/legal/contract/">{E(t["l1a"])}</a></div></div>
        <div class="tl"><i class="fas fa-circle-question"></i><div><h4>{E(t["l2h"])}</h4><p>{E(t["l2p"])}</p><a href="/legal/faq/">{E(t["l2a"])}</a></div></div>
        <div class="tl"><i class="fas fa-users"></i><div><h4>{E(t["l3h"])}</h4><p>{E(t["l3p"])}</p><a href="/legal/inheritance/">{E(t["l3a"])}</a></div></div>
      </div>
      <p class="disc">{E(t["disc"])}</p>
    </div>
  </section>

  <section class="s" id="join" style="padding-top:0">
    <div class="wrap">
      <div class="join">
        <div><h2>{E(t["jT"])}</h2><p>{E(t["jP"])}</p><ul>{jb}</ul></div>
        <form id="joinForm" novalidate>
          <label for="name">{E(t["fName"])}</label>
          <input class="field" id="name" type="text" placeholder="{E(t["fNamePh"])}" autocomplete="name">
          <label for="jemail">{E(t["fEmail"])}</label>
          <input class="field" id="jemail" type="email" placeholder="example@gmail.com" autocomplete="email" inputmode="email" dir="ltr">
          <input type="text" id="website" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;opacity:0" aria-hidden="true">
          <label for="phone">{E(t["fPhone"])} <small style="color:var(--muted);font-weight:400">{E(t["opt"])}</small></label>
          <input class="field" id="phone" type="tel" placeholder="06XXXXXXXX" autocomplete="tel" inputmode="tel" dir="ltr">
          <label for="interest">{E(t["fInt"])}</label>
          <select class="field" id="interest">{ints}</select>
          <div class="err" id="err"></div>
          <div class="okmsg" id="okmsg" style="display:none"></div>
          <button class="btn btn-primary" style="width:100%" type="submit"><i class="fas fa-paper-plane"></i> {E(t["jBtn"])}</button>
          <p class="consent">{t["consent"]}</p>
        </form>
      </div>
    </div>
  </section>

  <section class="s" id="faq" style="padding-top:0">
    <div class="wrap" style="max-width:800px">
      <div class="sh"><h2>{E(t["faqT"])}</h2></div>
      {faq}
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <div class="foot">
      <div><h5>Morocco Everything</h5><p style="margin:0;opacity:.8">{E(t["fAbout"])}</p></div>
      <div><h5>{E(t["fApp"])}</h5><a href="/market/{mq}">{E(t["nMarket"])}</a><a href="/discover/">{E(t["nDiscover"])}</a><a href="/about/">{E(ABOUT[L])}</a><a href="/legal/">{E(t["nLegal"])}</a></div>
      <div><h5>{E(t["fLegal"])}</h5><a href="/legal/">{E(t["fCharter"])}</a><a href="/legal/terms/">{E(t["fPriv"])}</a><a href="/legal/faq/">{E(t["l2h"])}</a></div>
      <div><h5>{E(t["fContact"])}</h5><a href="#" data-wa="Morocco Everything"><i class="fab fa-whatsapp"></i> WhatsApp</a><a href="mailto:mohammedaminelahbich7@gmail.com"><i class="fas fa-envelope"></i> Email</a><a href="/about/">{E(ABOUT[L])}</a><a href="/">العربية</a><a href="/fr/">Français</a><a href="/en/">English</a></div>
    </div>
    <div class="copy">© <span id="year">2027</span> Morocco Everything · {E(t["rights"])}</div>
  </div>
</footer>

<script>
  const TX = {J};
  const WA_NUMBER = "212660603527";
  const waLink = m => "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(m);
  const esc = s => String(s ?? "").replace(/[&<>"']/g, m => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[m]));
  document.querySelectorAll("[data-wa]").forEach(el => {{ el.href = waLink(el.dataset.wa); el.target = "_blank"; el.rel = "noopener"; }});
  document.querySelectorAll("[data-assist]").forEach(b => b.addEventListener("click", () => window.MoraAssistant && window.MoraAssistant.open()));

  // آخر الإعلانات
  (async () => {{
    const C = window.MORA_CONFIG || {{}};
    let rows = [];
    try {{
      const r = await fetch(C.supabaseUrl + "/rest/v1/listings?select=id,created_at,type,title,city,price,images&status=eq.approved&order=created_at.desc&limit=8", {{ headers: {{ apikey: C.supabaseAnonKey, Authorization: "Bearer " + C.supabaseAnonKey }} }});
      if (r.ok) rows = (await r.json()).map(x => ({{ ...x, id: "m" + x.id }}));
    }} catch (_) {{}}
    try {{ const d = await (await fetch("/listings.json", {{ cache: "no-store" }})).json(); if (Array.isArray(d.listings)) rows = rows.concat(d.listings); }} catch (_) {{}}
    rows = rows.slice(0, 8); if (!rows.length) return;
    const q = TX.lang === "ar" ? "" : "&lang=" + TX.lang;
    document.getElementById("ads").innerHTML = rows.map(x => {{
      const im = (x.images && x.images[0]) || x.image;
      const ph = /^https:\/\//.test(im || "") ? `<img src="${{esc(im)}}" alt="" loading="lazy">` : `<i class="fas fa-box-open"></i>`;
      const pr = x.price ? Number(x.price).toLocaleString(TX.lang === "ar" ? "ar-MA" : TX.lang) + " MAD" : "";
      return `<a class="ad" href="/market/?ad=${{encodeURIComponent(x.id)}}${{q}}"><div class="ph">${{ph}}</div><div class="bd"><span class="pill ${{x.type === "buy" ? "b" : ""}}">${{x.type === "buy" ? TX.buy : TX.sell}}</span><h3>${{esc(x.title)}}</h3><div class="pr">${{pr}}</div><div class="mt"><i class="fas fa-location-dot"></i> ${{esc(x.city || "")}}</div></div></a>`;
    }}).join("");
  }})();

  // التسجيل
  document.getElementById("joinForm").addEventListener("submit", async e => {{
    e.preventDefault();
    const $v = id => document.getElementById(id).value.trim();
    const name = $v("name"), email = $v("jemail").toLowerCase(), phone = $v("phone").replace(/\s|-/g, ""), interest = document.getElementById("interest").value;
    const err = document.getElementById("err"), okm = document.getElementById("okmsg"), btn = e.target.querySelector("button[type=submit]");
    if ($v("website")) return;
    if (name.length < 2) {{ err.textContent = TX.eName; return; }}
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]{{2,}}$/.test(email)) {{ err.textContent = TX.eEmail; return; }}
    if (phone && !/^(\+212|00212|0)[5-7]\d{{8}}$|^(\+|00)[1-9]\d{{7,14}}$/.test(phone)) {{ err.textContent = TX.ePhone; return; }}
    err.textContent = "";
    const msg = TX.joinMsg + "\n" + TX.fName + ": " + name + "\n" + TX.fEmail + ": " + email + (phone ? "\n" + TX.fPhone + ": " + phone : "") + "\n" + TX.fInt + ": " + interest;
    const old = btn.innerHTML; btn.disabled = true; btn.textContent = TX.sending;
    let saved = false;
    try {{
      const C = window.MORA_CONFIG || {{}};
      const r = await fetch(C.supabaseUrl + "/rest/v1/members", {{ method: "POST", headers: {{ apikey: C.supabaseAnonKey, Authorization: "Bearer " + C.supabaseAnonKey, "Content-Type": "application/json", Prefer: "return=minimal" }},
        body: JSON.stringify({{ name, email, phone: phone || null, city: null, interest, lang: TX.lang }}) }});
      saved = r.ok;
    }} catch (_) {{}}
    btn.disabled = false; btn.innerHTML = old;
    okm.style.display = "";
    okm.innerHTML = (saved ? TX.ok : TX.ko) + ' <a target="_blank" rel="noopener" href="' + waLink(msg) + '"><i class="fab fa-whatsapp"></i> ' + TX.waMore + '</a>';
    if (saved) e.target.reset();
  }});
  document.getElementById("year").textContent = new Date().getFullYear();
</script>
<script src="/config.js"></script>
<script src="/assistant.js" defer></script>
<script src="/tabbar.js" defer></script>
<script src="/lang.js"></script>
</body>
</html>
'''

for key, f in [("ar", "index.html"), ("fr", "fr/index.html"), ("en", "en/index.html")]:
    path = os.path.join(ROOT, f); old = open(path, encoding="utf-8").read()
    head = old[:old.index("  <style>")].rstrip() + "\n"
    # config.js must load before the ads script runs: move it into head
    if "/config.js" not in head:
        head += '  <script src="/config.js"></script>\n'
    page = head + CSS + body(T[key])
    page = page.replace('<script src="/config.js"></script>\n<script src="/assistant.js"', '<script src="/assistant.js"', 1)
    open(path, "w", encoding="utf-8").write(page)
    print("built", f, len(page))
