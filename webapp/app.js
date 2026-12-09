(function () {
  var tg = window.Telegram ? window.Telegram.WebApp : null;
  if (tg) {
    tg.ready();
    tg.expand();
  }
  var initData = tg ? tg.initData : "";
  var app = document.getElementById("app");

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function render(d) {
    var h = "";
    h += '<div class="card"><h2>Profil</h2>';
    h += '<div class="row"><span>Ism</span><span class="v">' + esc(d.name) + "</span></div>";
    h += '<div class="row"><span>Balans</span><span class="v">' + esc(d.balance_fmt) + " so'm</span></div>";
    h += "</div>";

    h += '<div class="card"><h2>Joriy tarif</h2>';
    h += '<div class="row"><span>Tarif</span><span class="v">' + esc(d.tarif_name) + "</span></div>";
    h += '<div class="row"><span>Limit</span><span class="v">' + esc(d.limit_txt) + "</span></div>";
    h += '<div class="row"><span>Qolgan kun</span><span class="v">' + esc(d.qolgan_txt) + "</span></div>";
    h += "</div>";

    h += '<div class="card"><h2>Barcha tariflar</h2>';
    (d.tariflar || []).forEach(function (t) {
      h += '<div class="tarif-card' + (t.current ? " current" : "") + '">';
      h += '<div class="tarif-name">' + esc(t.name) + (t.current ? '<span class="badge">Joriy</span>' : "") + "</div>";
      h += '<div class="tarif-price">' + esc(t.price_txt) + "</div>";
      h += '<div class="tarif-feats">' + (t.features || []).map(function (f) { return "• " + esc(f); }).join("<br>") + "</div>";
      h += "</div>";
    });
    h += "</div>";

    h += '<button class="big-btn" id="aiBtn">🤖 AI vositalarini ochish</button>';
    app.innerHTML = h;

    var btn = document.getElementById("aiBtn");
    btn.addEventListener("click", function () {
      if (tg) {
        tg.sendData(JSON.stringify({ action: "open_ai" }));
        tg.close();
      }
    });
  }

  function renderError(msg) {
    app.innerHTML = '<div class="center">' + esc(msg) + "</div>";
  }

  if (!initData) {
    renderError("Bu sahifa faqat Telegram bot ichidan ochilishi kerak.");
    return;
  }

  fetch("/api/me?" + new URLSearchParams({ initData: initData }).toString())
    .then(function (r) { return r.json(); })
    .then(function (d) {
      if (d.error === "not_registered") {
        renderError("Avval botda /start bosib ro'yxatdan o'ting.");
        return;
      }
      if (d.error) {
        renderError("Xatolik: " + d.error);
        return;
      }
      render(d);
    })
    .catch(function () {
      renderError("Ma'lumotlarni yuklab bo'lmadi. Qayta urinib ko'ring.");
    });
})();
