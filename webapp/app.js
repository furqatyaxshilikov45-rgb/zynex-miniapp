(function () {
  var tg = window.Telegram ? window.Telegram.WebApp : null;
  if (tg) {
    tg.ready();
    tg.expand();
  }
  var initData = tg ? tg.initData : "";
  var app = document.getElementById("app");
  var toastEl = document.getElementById("toast");
  var lastD = null;
  var chatHistory = [];
  var chatBusy = false;

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function toast(msg) {
    toastEl.textContent = msg;
    toastEl.className = "toast show";
    setTimeout(function () { toastEl.className = "toast"; }, 2200);
  }

  function navbarHtml(active) {
    function cls(p) { return "navitem" + (p === active ? " active" : ""); }
    var h = "";
    h += '<div class="navbar">';
    h += '<div class="' + cls("home") + '" data-p="home"><div class="navicon">\uD83C\uDFE0</div><div class="navlabel">Bosh sahifa</div></div>';
    h += '<div class="navitem" data-p="ai"><div class="navcenter">\uD83E\uDD16</div></div>';
    h += '<div class="' + cls("sozlama") + '" data-p="sozlama"><div class="navicon">\u2699\uFE0F</div><div class="navlabel">Sozlamalar</div></div>';
    h += "</div>";
    return h;
  }

  function bindNav() {
    Array.prototype.forEach.call(document.querySelectorAll(".navitem"), function (el) {
      el.addEventListener("click", function () {
        var p = el.getAttribute("data-p");
        if (p === "home" || p === "ai") { renderHome(lastD); return; }
        if (p === "sozlama") { renderSettings(lastD); return; }
      });
    });
  }

  function chatBubble(m) {
    if (m.role === "ai") {
      return '<div class="msgrow ai"><div class="aiavatar"></div><div class="msg ai">' + esc(m.text) + "</div></div>";
    }
    return '<div class="msgrow user"><div class="msg user">' + esc(m.text) + "</div></div>";
  }

  function renderChatMsgs() {
    var box = document.getElementById("chatMsgs");
    if (!box) return;
    var h = "";
    for (var i = 0; i < chatHistory.length; i++) {
      h += chatBubble(chatHistory[i]);
    }
    if (chatBusy) {
      h += '<div class="msgrow ai"><div class="aiavatar"></div><div class="msg ai typingdots"><span></span><span></span><span></span></div></div>';
    }
    box.innerHTML = h;
    box.scrollTop = box.scrollHeight + 999;
  }

  function sendChat() {
    if (chatBusy) return;
    var inp = document.getElementById("chatInput");
    var text = (inp.value || "").trim();
    if (!text) return;
    inp.value = "";
    chatHistory.push({ role: "user", text: text });
    chatBusy = true;
    renderChatMsgs();
    fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        initData: initData,
        message: text,
        history: chatHistory.map(function (m) { return { role: m.role, text: m.text }; })
      })
    })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        chatBusy = false;
        if (j && j.reply) {
          chatHistory.push({ role: "ai", text: j.reply });
        } else {
          chatHistory.push({ role: "ai", text: "Kechirasiz, xatolik yuz berdi. Birozdan keyin qayta urinib ko'ring." });
        }
        renderChatMsgs();
      })
      .catch(function () {
        chatBusy = false;
        chatHistory.push({ role: "ai", text: "Internet aloqasida xatolik. Qayta urinib ko'ring." });
        renderChatMsgs();
      });
  }

  function featureCard(icon, title, sub, q) {
    var h = "";
    h += '<div class="featcard" data-q="' + esc(q) + '">';
    h += '<div class="featicon">' + icon + "</div>";
    h += '<div class="feattext"><div class="feattitle">' + esc(title) + '</div><div class="featsub">' + esc(sub) + "</div></div>";
    h += '<div class="featarrow">›</div>';
    h += "</div>";
    return h;
  }

  function renderHome(d) {
    lastD = d;
    var h = "";
    h += '<div class="topbar2">';
    h += '<div class="tb2left"><div class="logoZ">Z</div><div><div class="brandname">ZYNEX AI</div><div class="brandsub">Sun\'iy intellekt yordamchisi</div></div></div>';
    h += '<div class="tb2right"><div class="gearbtn" id="gearBtn">⚙️</div></div>';
    h += "</div>";

    h += '<div class="hero heroSmall"><div class="orbit">';
    h += '<div class="heroglow"></div><div class="ringled"></div><div class="ringled2"></div>';
    h += '<div class="core"><img src="IMG_20261211_155634_856.jpg" alt="ZYNEX AI"></div>';
    h += "</div></div>";

    h += '<div class="welcomebubble">👋 Salom! Men ZYNEX AI yordamchingizman.<br>Bugun sizga qanday yordam beray?</div>';

    h += '<div class="featgrid">';
    h += featureCard("✍️", "She'r yozish", "Ijodiy matnlar", "Menga qisqa she'r yoz");
    h += featureCard("🌐", "Tarjima", "Har qanday til", "Quyidagini ingliz tiliga tarjima qil: ");
    h += featureCard("💡", "Maslahat", "Hayot uchun", "Menga foydali maslahat ber");
    h += featureCard("💻", "Kod yozish", "Dasturlash yordami", "Menga kod yozishda yordam ber: ");
    h += "</div>";

    h += '<div class="chatwrap chatwrapHome"><div class="chatmsgs" id="chatMsgs"></div></div>';

    h += '<div class="chatinputin">';
    h += '<input type="text" id="chatInput" class="chatinput" placeholder="Xabar yozing...">';
    h += '<button class="chatsend" id="chatSend">→</button>';
    h += "</div>";

    h += navbarHtml("home");

    app.innerHTML = h;
    renderChatMsgs();

    document.getElementById("chatSend").addEventListener("click", sendChat);
    document.getElementById("chatInput").addEventListener("keydown", function (e) {
      if (e.key === "Enter") { e.preventDefault(); sendChat(); }
    });
    document.getElementById("gearBtn").addEventListener("click", function () { renderSettings(lastD); });
    Array.prototype.forEach.call(document.querySelectorAll(".featcard"), function (el) {
      el.addEventListener("click", function () {
        document.getElementById("chatInput").value = el.getAttribute("data-q");
        sendChat();
      });
    });

    bindNav();
  }

  function settingsRow(icon, label, right) {
    var h = "";
    h += '<div class="setrow"><div class="seticon">' + icon + "</div>";
    h += '<div class="setlabel">' + esc(label) + "</div>";
    h += '<div class="setright">' + right + "</div></div>";
    return h;
  }

  function renderSettings(d) {
    var h = "";
    h += '<div class="topbar2">';
    h += '<div class="tb2left"><div class="backbtn" id="setBack">←</div><div><div class="brandname">Sozlamalar</div></div></div>';
    h += "</div>";

    h += '<div class="card profilecard">';
    h += '<div class="avatar">Z</div>';
    h += '<div><div class="pname">ZYNEX AI</div><div class="herosub">Sun\'iy intellekt yordamchisi</div></div>';
    h += "</div>";

    h += '<div class="card">';
    h += settingsRow("👤", "Foydalanuvchi", esc((d && d.name) || "-"));
    h += settingsRow("💎", "Tarif", esc((d && d.tarif_name) || "-"));
    h += "</div>";

    h += '<div class="card">';
    h += settingsRow("🌐", "Til", "O'zbekcha");
    h += settingsRow("🎨", "Mavzu", "Neon (binafsha)");
    h += "</div>";

    h += '<button class="exitbtn" id="exitBtn">↪ Chiqish</button>';

    h += navbarHtml("sozlama");

    app.innerHTML = h;

    document.getElementById("setBack").addEventListener("click", function () { renderHome(lastD); });
    document.getElementById("exitBtn").addEventListener("click", function () { if (tg) tg.close(); });

    bindNav();
  }

  function renderError(msg) {
    app.innerHTML = '<div class="errbox">⚠️ ' + esc(msg) + "</div>";
  }

  if (!initData) {
    renderError("Bu ilova faqat Telegram ichida ishlaydi.");
  } else {
    fetch("/api/me?initData=" + encodeURIComponent(initData))
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (d && d.error) { renderError("Ma'lumot topilmadi: " + d.error); return; }
        renderHome(d);
      })
      .catch(function () { renderError("Server bilan bog'lanishda xatolik."); });
  }
})();
