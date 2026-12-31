/* Morocco Everything — أيقونة اللغات 🌐
   العربية / Français / English: نسخ مترجمة يدوياً
   باقي اللغات: ترجمة تلقائية عبر Google Translate */
(function () {
  var NATIVE = { ar: "/", fr: "/fr/", en: "/en/" };
  var LANGS = [
    ["ar","العربية"],["fr","Français"],["en","English"],
    ["es","Español"],["de","Deutsch"],["it","Italiano"],["pt","Português"],["nl","Nederlands"],
    ["tr","Türkçe"],["ru","Русский"],["uk","Українська"],["pl","Polski"],["ro","Română"],
    ["el","Ελληνικά"],["sv","Svenska"],["no","Norsk"],["da","Dansk"],["fi","Suomi"],
    ["cs","Čeština"],["hu","Magyar"],["bg","Български"],["sr","Српски"],["hr","Hrvatski"],
    ["sq","Shqip"],["zh-CN","中文 (简体)"],["zh-TW","中文 (繁體)"],["ja","日本語"],["ko","한국어"],
    ["hi","हिन्दी"],["bn","বাংলা"],["ur","اردو"],["fa","فارسی"],["ps","پښتو"],["ku","Kurdî"],
    ["he","עברית"],["id","Bahasa Indonesia"],["ms","Bahasa Melayu"],["tl","Filipino"],
    ["th","ไทย"],["vi","Tiếng Việt"],["ta","தமிழ்"],["te","తెలుగు"],["mr","मराठी"],
    ["pa","ਪੰਜਾਬੀ"],["gu","ગુજરાતી"],["sw","Kiswahili"],["am","አማርኛ"],["ha","Hausa"],
    ["yo","Yorùbá"],["ig","Igbo"],["zu","isiZulu"],["af","Afrikaans"],["so","Soomaali"],
    ["wo","Wolof"],["az","Azərbaycan"],["kk","Қазақ"],["uz","Oʻzbek"],["ka","ქართული"],
    ["hy","Հայերեն"],["sk","Slovenčina"],["sl","Slovenščina"],["lt","Lietuvių"],["lv","Latviešu"],
    ["et","Eesti"],["ga","Gaeilge"],["eo","Esperanto"]
  ];
  var RTL = ["ar","ur","fa","ps","he","ku"];
  var LABEL = { ar: "اللغة", fr: "Langue", en: "Language" };

  var pageLang = (document.documentElement.lang || "ar").slice(0, 2);
  var isMarket = location.pathname.indexOf("/market") === 0;
  var p0 = location.pathname;
  var hasNative = p0 === "/" || p0 === "/index.html" || p0.indexOf("/fr") === 0 || p0.indexOf("/en") === 0 || isMarket;
  if (!hasNative) NATIVE = { ar: p0 };

  function getCookie() {
    var m = document.cookie.match(/(?:^|;\s*)googtrans=([^;]+)/);
    return m ? decodeURIComponent(m[1]).split("/").pop() : "";
  }
  function setCookie(v) {
    var host = location.hostname, exp = v ? "" : ";expires=Thu, 01 Jan 1970 00:00:00 GMT";
    var val = v ? "/auto/" + v : "";
    document.cookie = "googtrans=" + val + ";path=/" + exp;
    document.cookie = "googtrans=" + val + ";path=/;domain=" + host + exp;
    document.cookie = "googtrans=" + val + ";path=/;domain=." + host + exp;
  }

  var current = getCookie() || pageLang;
  if (isMarket && !getCookie()) current = localStorage.getItem("mora-lang") || pageLang;

  function choose(code) {
    if (NATIVE[code]) {
      setCookie("");
      localStorage.setItem("mora-lang", code);
      if (isMarket) location.href = "/market/?lang=" + code;
      else location.href = NATIVE[code];
    } else {
      setCookie(code);
      location.reload();
    }
  }

  var css = document.createElement("style");
  css.textContent =
    ".gl{position:relative}" +
    ".gl-btn{display:flex;align-items:center;gap:6px;background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.35);border-radius:10px;padding:6px 10px;font:inherit;font-size:.9rem;cursor:pointer;white-space:nowrap}" +
    ".gl-btn:hover{background:rgba(255,255,255,.22)}" +
    ".gl-panel{display:none;position:absolute;top:calc(100% + 8px);inset-inline-end:0;width:260px;max-height:65vh;background:#fff;color:#0f172a;border-radius:14px;box-shadow:0 20px 50px rgba(0,0,0,.25);z-index:200;overflow:hidden;flex-direction:column}" +
    ".gl.open .gl-panel{display:flex}" +
    ".gl-search{margin:10px;padding:9px 12px;border:1px solid #e5e9ec;border-radius:10px;font:inherit}" +
    ".gl-list{overflow:auto;padding:0 6px 8px}" +
    ".gl-item{display:flex;justify-content:space-between;align-items:center;width:100%;text-align:start;background:none;border:0;padding:8px 10px;border-radius:8px;font:inherit;cursor:pointer;color:inherit}" +
    ".gl-item:hover{background:#f1f5f3}.gl-item.on{background:#e8b931;font-weight:700}" +
    ".gl-item small{color:#64748b;font-size:.72rem}" +
    ".gl-sep{border-top:1px solid #e5e9ec;margin:6px 4px}" +
    ".goog-te-banner-frame,.skiptranslate iframe,#goog-gt-tt,.goog-te-balloon-frame,.VIpgJd-ZVi9od-ORHb-OEVmcd,.VIpgJd-ZVi9od-aZ2wEe-wOHMyf{display:none!important}" +
    "body{top:0!important}.goog-text-highlight{background:none!important;box-shadow:none!important}" +
    "#gt-el{display:none}@media(max-width:480px){.gl-btn span{display:none}.logo{font-size:1rem!important}}";
  document.head.appendChild(css);

  var wrap = document.createElement("div");
  wrap.className = "gl notranslate";
  wrap.setAttribute("translate", "no");
  var cur = LANGS.find(function (l) { return l[0] === current; }) || LANGS[0];
  wrap.innerHTML =
    '<button class="gl-btn" type="button" aria-haspopup="listbox" aria-label="' + (LABEL[pageLang] || "Language") + '">' +
    '<i class="fas fa-globe"></i><span>' + cur[1] + '</span><i class="fas fa-chevron-down" style="font-size:.7rem"></i></button>' +
    '<div class="gl-panel" role="listbox"><input class="gl-search" type="search" placeholder="🔍 ' + (LABEL[pageLang] || "Language") + '..."><div class="gl-list"></div></div>';

  var list = wrap.querySelector(".gl-list");
  function draw(filter) {
    var f = (filter || "").toLowerCase(), html = "";
    LANGS.forEach(function (l, i) {
      if (f && l[1].toLowerCase().indexOf(f) < 0 && l[0].toLowerCase().indexOf(f) < 0) return;
      if (i === 3 && !f) html += '<div class="gl-sep"></div>';
      html += '<button class="gl-item' + (l[0] === current ? " on" : "") + '" data-code="' + l[0] + '"><span>' + l[1] + "</span>" +
        (NATIVE[l[0]] ? "" : "<small>auto</small>") + "</button>";
    });
    list.innerHTML = html;
  }
  draw("");

  wrap.querySelector(".gl-btn").addEventListener("click", function (e) {
    e.stopPropagation();
    wrap.classList.toggle("open");
    if (wrap.classList.contains("open")) wrap.querySelector(".gl-search").focus();
  });
  wrap.querySelector(".gl-search").addEventListener("input", function (e) { draw(e.target.value); });
  wrap.addEventListener("click", function (e) {
    e.stopPropagation();
    var b = e.target.closest(".gl-item");
    if (b && b.dataset.code !== current) choose(b.dataset.code);
    else if (b) wrap.classList.remove("open");
  });
  document.addEventListener("click", function () { wrap.classList.remove("open"); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") wrap.classList.remove("open"); });

  function mount() {
    document.querySelectorAll(".lang").forEach(function (el) { el.remove(); });
    var menu = document.getElementById("menuBtn");
    var nav = document.querySelector("header .nav");
    if (menu) menu.parentNode.insertBefore(wrap, menu);
    else if (document.querySelector(".nav-r")) document.querySelector(".nav-r").appendChild(wrap);
    else if (nav) nav.appendChild(wrap);
    var logo = document.querySelector(".logo");
    if (logo) { logo.classList.add("notranslate"); logo.setAttribute("translate", "no"); }

    var target = getCookie();
    if (target && !NATIVE[target]) {
      document.documentElement.dir = RTL.indexOf(target) >= 0 ? "rtl" : "ltr";
      var el = document.createElement("div"); el.id = "gt-el"; document.body.appendChild(el);
      window.moraGT = function () {
        new google.translate.TranslateElement({ pageLanguage: pageLang, autoDisplay: false }, "gt-el");
      };
      var s = document.createElement("script");
      s.src = "https://translate.google.com/translate_a/element.js?cb=moraGT";
      document.body.appendChild(s);
    } else if (target && NATIVE[target]) {
      setCookie("");
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount); else mount();
})();
