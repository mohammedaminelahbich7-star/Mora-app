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
    ".mtab a i{font-size:1.15rem}.mtab a.on{color:#006233}" +
    ".mtab a.post i{width:46px;height:46px;margin-top:-22px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,#ff5a52,#c1272d 70%);color:#fff;box-shadow:0 10px 24px -6px rgba(193,39,45,.7),0 0 0 3px #d9a441;border:4px solid #fff;width:58px;height:58px;margin-top:-30px;font-size:1.4rem}" +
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

  // رأس موحد فكل الصفحات: نفس الروابط ونفس الشعار
  var H = {
    ar: ["السوق", "اكتشف المغرب", "القانون", "المساعد", "نشر إعلان"],
    fr: ["Marché", "Découvrir", "Juridique", "Assistant", "Publier"],
    en: ["Market", "Discover", "Legal", "Assistant", "Post an ad"]
  }[lang] || ["السوق", "اكتشف المغرب", "القانون", "المساعد", "نشر إعلان"];
  var navR = document.querySelector("header .nav-r");
  var logo = document.querySelector("header .logo");
  if (navR && !navR.querySelector(".post")) {
    var hc = document.createElement("style");
    hc.textContent = "header .nav{height:64px}header .logo{display:flex;align-items:center;gap:10px;font-weight:900;text-decoration:none;white-space:nowrap;letter-spacing:.2px}header .logo img{width:32px;height:32px;border-radius:9px}" +
      "header .nl{padding:8px 12px;border-radius:10px;font-weight:700;font-size:.95rem;color:#fff!important;text-decoration:none;background:none;border:0;font-family:inherit;cursor:pointer;opacity:.92}header .nl:hover{background:rgba(255,255,255,.1);opacity:1}" +
      "header .post{display:inline-flex;gap:8px;align-items:center;background:#d9a441;color:#2a2110!important;font-weight:800;padding:9px 16px;border-radius:12px;text-decoration:none;margin-inline-start:6px}" +
      "header .nav-r{display:flex;align-items:center;gap:6px}@media(max-width:820px){header .nl{display:none}header .post span{display:none}header .post{padding:9px 12px}}";
    document.head.appendChild(hc);
    Array.prototype.slice.call(navR.children).forEach(function (c) { if (c.tagName === "A") c.remove(); });
    var box = document.createElement("span"); box.style.display = "contents";
    box.innerHTML = '<a class="nl" href="/market/' + q + '">' + H[0] + '</a><a class="nl" href="/discover/">' + H[1] + '</a><a class="nl" href="/legal/">' + H[2] + '</a><button class="nl" type="button" data-ma>' + H[3] + '</button><a class="post" href="/market/' + q + '#sell"><i class="fas fa-plus"></i><span>' + H[4] + "</span></a>";
    navR.insertBefore(box, navR.firstChild);
    box.addEventListener("click", function (e) {
      var t = e.target.closest("[data-ma]"); if (t) { e.preventDefault(); if (window.MoraAssistant) window.MoraAssistant.open(); return; }
      var p = e.target.closest(".post"); if (p && /^\/market\//.test(path) && typeof window.openDlg === "function") { e.preventDefault(); window.openDlg("sell"); }
    });
    if (logo) logo.innerHTML = '<img src="/icons/icon-192.png" alt="" width="32" height="32"><span>Morocco Everything</span>';
  }
})();
if ("serviceWorker" in navigator) window.addEventListener("load", function () { navigator.serviceWorker.register("/sw.js").catch(function () {}); });
