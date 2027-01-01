/* شريط تنقل سفلي على الهاتف (بحال التطبيقات): الرئيسية، السوق، نشر، اكتشف، المساعد */
(function () {
  if (window.__moraTabbar) return; window.__moraTabbar = true;
  var path = location.pathname;
  var lang = /^\/fr\//.test(path) ? "fr" : /^\/en\//.test(path) ? "en" :
    (new URLSearchParams(location.search).get("lang") || localStorage.getItem("mora-lang") || "ar");
  var L = {
    ar: ["الرئيسية", "السوق", "نشر", "اكتشف", "المساعد"],
    fr: ["Accueil", "Marché", "Publier", "Découvrir", "Assistant"],
    en: ["Home", "Market", "Post", "Discover", "Assistant"]
  }[lang] || ["الرئيسية", "السوق", "نشر", "اكتشف", "المساعد"];
  var q = lang === "ar" ? "" : "?lang=" + lang;
  var home = lang === "fr" ? "/fr/" : lang === "en" ? "/en/" : "/";
  var items = [
    [home, "fa-house", L[0], path === "/" || path === "/fr/" || path === "/en/"],
    ["/market/" + q, "fa-store", L[1], /^\/market\//.test(path) && location.hash !== "#sell"],
    ["/market/" + q + "#sell", "fa-plus", L[2], false, "post"],
    ["/discover/", "fa-map-location-dot", L[3], /^\/discover\//.test(path)],
    ["#assistant", "fa-robot", L[4], false, "ai"]
  ];
  var css = document.createElement("style");
  css.textContent =
    ".mtab{position:fixed;left:0;right:0;bottom:0;z-index:70;display:none;background:rgba(255,255,255,.96);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-top:1px solid #ece6dc;padding:6px 6px calc(6px + env(safe-area-inset-bottom));font-family:'Cairo',system-ui,sans-serif}" +
    ".mtab a{flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;color:#6b7280;text-decoration:none;font-size:.7rem;font-weight:700;padding:4px 0}" +
    ".mtab a i{font-size:1.15rem}.mtab a.on{color:#1e6b5c}" +
    ".mtab a.post i{width:46px;height:46px;margin-top:-22px;border-radius:50%;display:grid;place-items:center;background:#d9a441;color:#2a2110;box-shadow:0 8px 20px -8px rgba(160,110,20,.6);border:4px solid #fff}" +
    "@media(max-width:820px){.mtab{display:flex}body{padding-bottom:74px}.mora-ai-btn{display:none!important}}";
  document.head.appendChild(css);
  var nav = document.createElement("nav");
  nav.className = "mtab notranslate"; nav.setAttribute("aria-label", "app");
  nav.innerHTML = items.map(function (it) {
    return '<a href="' + it[0] + '" class="' + (it[3] ? "on " : "") + (it[4] || "") + '"><i class="fas ' + it[1] + '"></i><span>' + it[2] + "</span></a>";
  }).join("");
  nav.addEventListener("click", function (e) {
    var a = e.target.closest("a"); if (!a) return;
    if (a.classList.contains("ai")) { e.preventDefault(); if (window.MoraAssistant) window.MoraAssistant.open(); }
    else if (a.classList.contains("post") && /^\/market\//.test(path) && typeof window.openDlg === "function") { e.preventDefault(); window.openDlg("sell"); }
  });
  document.body.appendChild(nav);
})();
