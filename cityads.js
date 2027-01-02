/* محلات مسجلة فالمنصة (من السوق، بعد موافقة الأدمين) + زر "سجل محلك" فصفحات المدن */
(function () {
  var box = document.getElementById("biz"); if (!box) return;
  var sm = document.querySelector(".hero h1 small"), city = sm ? sm.textContent.trim() : "";
  var C = window.MORA_CONFIG || {}; var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (m) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]; }); };
  var CATS = { restaurants: "مطعم", hotels: "فندق/رياض", tourism: "مزار/جولة", nightlife: "سهرات", health: "صحة", services: "خدمة" };
  if (!C.supabaseUrl || !city) return;
  var url = C.supabaseUrl + "/rest/v1/listings?select=id,category,title,phone,images&status=eq.approved&type=eq.sell&city=eq." + encodeURIComponent(city) + "&category=in.(" + Object.keys(CATS).join(",") + ")&order=created_at.desc&limit=12";
  fetch(url, { headers: { apikey: C.supabaseAnonKey, Authorization: "Bearer " + C.supabaseAnonKey } }).then(function (r) { return r.ok ? r.json() : []; }).then(function (rows) {
    if (!rows || !rows.length) return;
    var list = box.querySelector(".biz-list");
    list.innerHTML = rows.map(function (x) {
      var img = (x.images || []).filter(function (u) { return /^https:\/\//.test(u); })[0];
      return '<a class="pl" style="flex-direction:column;text-decoration:none;color:inherit" href="/market/?ad=m' + x.id + '">' + (img ? '<img src="' + esc(img) + '" alt="" loading="lazy" style="width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:10px">' : "") +
        '<div><b>' + esc(x.title) + '</b><small>' + esc(CATS[x.category] || "") + ' · <span style="color:#006233;font-weight:800">✔ مراجَع</span></small>' + (x.phone ? '<small dir="ltr">' + esc(x.phone) + "</small>" : "") + "</div></a>";
    }).join("");
    list.style.display = "";
  }).catch(function () {});
})();
