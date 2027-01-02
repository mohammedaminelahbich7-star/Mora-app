/* شاشة الترحيب: كتبان فأول زيارة، وكل مرة كيتحل التطبيق المثبت (مرة فالجلسة). */
(function () {
  try {
    var standalone = (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone || /[?&]app=1/.test(location.search);
    var seen = localStorage.getItem("mora_welcome_seen");
    var shown = sessionStorage.getItem("mora_welcome_shown");
    if (/[?&]welcome=1/.test(location.search)) { seen = null; shown = null; }
    if ((seen && !standalone) || shown) return;
  } catch (e) { return; }
  var L = (document.documentElement.lang || "ar").slice(0, 2);
  var T = {
    ar: { tag: "كل المغرب فتطبيق واحد", f: [["fa-store", "سوق مجاني", "شري وبيع مباشرة، بلا سمسار"], ["fa-map-location-dot", "اكتشف المغرب", "21 مدينة: مزارات، ماكلة، فنادق وصحة"], ["fa-robot", "مساعد ذكي وأدوات قانونية", "جواب فوري، حاسبة الإرث ونماذج العقود"]], go: "ابدأ", post: "نشر إعلان", skip: "تخطي" },
    fr: { tag: "Tout le Maroc dans une app", f: [["fa-store", "Marché gratuit", "Achetez et vendez en direct, sans intermédiaire"], ["fa-map-location-dot", "Découvrir le Maroc", "21 villes : sites, cuisine, hôtels, santé"], ["fa-robot", "Assistant IA et outils juridiques", "Réponses instantanées, héritage, contrats"]], go: "Commencer", post: "Publier une annonce", skip: "Passer" },
    en: { tag: "All of Morocco in one app", f: [["fa-store", "Free marketplace", "Buy and sell directly, no middlemen"], ["fa-map-location-dot", "Discover Morocco", "21 cities: sights, food, hotels, health"], ["fa-robot", "AI assistant & legal tools", "Instant answers, inheritance, contracts"]], go: "Get started", post: "Post an ad", skip: "Skip" }
  }[L] || null;
  if (!T) return;
  var base = L === "ar" ? "/" : "/" + L + "/";
  var css = document.createElement("style");
  css.textContent = ".mw{position:fixed;inset:0;z-index:9999;display:flex;align-items:center;justify-content:center;padding:24px;color:#fff;font-family:'Cairo',system-ui,sans-serif;background:radial-gradient(700px 420px at 100% 110%,rgba(193,39,45,.5),transparent 60%),radial-gradient(600px 380px at 0% -10%,rgba(217,164,65,.18),transparent 60%),linear-gradient(150deg,#003d20,#006233 60%,#00853f);transition:opacity .35s}" +
    ".mw.out{opacity:0;pointer-events:none}.mw-in{width:100%;max-width:420px;text-align:center;animation:mwUp .6s ease both}" +
    "@keyframes mwUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}" +
    ".mw-logo{width:96px;height:96px;border-radius:26px;box-shadow:0 18px 40px rgba(0,0,0,.3),0 0 0 3px rgba(255,255,255,.18);animation:mwPop .7s cubic-bezier(.2,1.4,.4,1) both}" +
    "@keyframes mwPop{from{transform:scale(.6);opacity:0}to{transform:none;opacity:1}}" +
    ".mw h1{margin:16px 0 2px;font-size:1.9rem;font-weight:900;letter-spacing:.2px}.mw .tg{opacity:.9;margin:0 0 22px}" +
    ".mw-f{display:grid;gap:10px;text-align:start;margin-bottom:22px}.mw-f div{display:flex;gap:12px;align-items:center;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.14);border-radius:16px;padding:12px 14px;backdrop-filter:blur(6px)}" +
    ".mw-f i{width:42px;height:42px;flex:none;border-radius:12px;display:grid;place-items:center;background:#fff;color:#006233;font-size:1.1rem}.mw-f div:nth-child(2) i{color:#c1272d}.mw-f b{display:block}.mw-f small{opacity:.85}" +
    ".mw-b{display:grid;gap:10px}.mw-b a,.mw-b button{font:inherit;font-weight:800;font-size:1.05rem;border:0;border-radius:16px;padding:14px;cursor:pointer;text-decoration:none;display:block}" +
    ".mw-go{background:#fff;color:#006233}.mw-post{background:#c1272d;color:#fff}.mw-skip{position:absolute;top:14px;inset-inline-end:16px;background:none;border:0;color:#fff;opacity:.8;font:inherit;cursor:pointer}" +
    ".mw-bar{height:4px;width:64px;border-radius:4px;margin:18px auto 0;background:linear-gradient(90deg,#c1272d 50%,#fff 50%)}";
  document.head.appendChild(css);
  var el = document.createElement("div");
  el.className = "mw"; el.setAttribute("role", "dialog"); el.setAttribute("aria-label", "Morocco Everything");
  el.innerHTML = '<button class="mw-skip" type="button">' + T.skip + '</button><div class="mw-in"><img class="mw-logo" src="/icons/icon-192.png" alt=""><h1>Morocco Everything</h1><p class="tg">' + T.tag + '</p><div class="mw-f">' +
    T.f.map(function (x) { return '<div><i class="fas ' + x[0] + '"></i><span><b>' + x[1] + "</b><small>" + x[2] + "</small></span></div>"; }).join("") +
    '</div><div class="mw-b"><button class="mw-go" type="button">' + T.go + '</button><a class="mw-post" href="/market/' + (L === "ar" ? "" : "?lang=" + L) + '#sell">' + T.post + '</a></div><div class="mw-bar"></div></div>';
  function close() { try { localStorage.setItem("mora_welcome_seen", "1"); sessionStorage.setItem("mora_welcome_shown", "1"); } catch (e) {} el.classList.add("out"); document.documentElement.style.overflow = ""; setTimeout(function () { el.remove(); }, 400); }
  el.querySelector(".mw-go").onclick = close; el.querySelector(".mw-skip").onclick = close;
  el.querySelector(".mw-post").addEventListener("click", function () { try { localStorage.setItem("mora_welcome_seen", "1"); sessionStorage.setItem("mora_welcome_shown", "1"); } catch (e) {} });
  document.documentElement.style.overflow = "hidden";
  (document.body || document.documentElement).appendChild(el);
})();
