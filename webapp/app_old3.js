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
        toast("Tez orada ishga tushadi \uD83D\uDE80");
      });
    });
  }

  function chatBubble(m) {
    if (m.role === "ai") {
      return '<div class="msgrow ai"><div class="aiavatar"></div><div class="msg msg-ai">' + esc(m.text).replace(/\n/g, "<br>") + "</div></div>";
    }
    return '<div class="msgrow user"><div class="msg msg-user">' + esc(m.text).replace(/\n/g, "<br>") + "</div></div>";
  }

  function renderChatMsgs() {
    var box = document.getElementById("chatMsgs");
    if (!box) return;
    var h = "";
    if (!chatHistory.length) {
      h += '<div class="chatintro">\uD83E\uDD16 Salom! Men ZYNEX AI yordamchiman. Savolingizni yozing.</div>';
    }
    for (var i = 0; i < chatHistory.length; i++) h += chatBubble(chatHistory[i]);
    if (chatBusy) h += '<div class="msgrow ai"><div class="aiavatar"></div><div class="msg msg-ai msg-typing"><span class="typingdots"><span></span><span></span><span></span></span></div></div>';
    box.innerHTML = h;
    box.scrollTop = box.scrollHeight;
  }

  function sendChat() {
    if (chatBusy) return;
    var input = document.getElementById("chatInput");
    var text = (input.value || "").trim();
    if (!text) return;
    input.value = "";
    chatHistory.push({ role: "user", text: text });
    chatBusy = true;
    renderChatMsgs();
    fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ initData: initData, message: text, history: chatHistory.slice(0, -1) })
    })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        chatBusy = false;
        if (d.error) {
          chatHistory.push({ role: "ai", text: "Xatolik yuz berdi. Birozdan keyin qayta urinib ko'ring." });
        } else {
          chatHistory.push({ role: "ai", text: d.reply || "..." });
        }
        renderChatMsgs();
      })
      .catch(function () {
        chatBusy = false;
        chatHistory.push({ role: "ai", text: "Internet aloqasi bilan muammo. Qayta urinib ko'ring." });
        renderChatMsgs();
      });
  }

  function renderHome(d) {
    lastD = d;
    var h = "";

    h += '<div class="topbar">';
    h += '<div class="logoZ">Z</div>';
    h += '<div><div class="brandname">ZYNEX AI</div><div class="brandsub">mini app</div></div>';
    h += "</div>";

    h += '<div class="hero heroSmall">';
    h += '<div class="orbit"><div class="heroglow"></div><div class="ringled"></div><div class="ringled2"></div><div class="core"><img src="IMG_20261211_155634_856.jpg" alt="ZYNEX AI"></div></div>';
    h += '<div class="heroname">ZYNEX AI</div>';
    h += '<div class="herosub">Intellekt bilan birga rivojlan!</div>';
    h += "</div>";

    h += '<div class="suggestrow">';
    h += '<div class="suggestchip" data-q="Menga qisqa she\'r yoz">\u270D\uFE0F She\'r yoz</div>';
    h += '<div class="suggestchip" data-q="Quyidagini ingliz tiliga tarjima qil: ">\uD83C\uDF10 Tarjima qil</div>';
    h += '<div class="suggestchip" data-q="Menga foydali maslahat ber">\uD83D\uDCA1 Maslahat ber</div>';
    h += '<div class="suggestchip" data-q="Qiziqarli fakt ayt">\u2728 Qiziqarli fakt</div>';
    h += "</div>";

    h += '<div class="chatwrap chatwrapHome">';
    h += '<div class="chatmsgs" id="chatMsgs"></div>';
    h += "</div>";

    h += '<div class="chatinputin">';
    h += '<input type="text" id="chatInput" class="chatinput" placeholder="Xabar yozing...">';
    h += '<button class="chatsend" id="chatSend">\u2192</button>';
    h += "</div>";

    h += navbarHtml("home");

    app.innerHTML = h;
    renderChatMsgs();

    document.getElementById("chatSend").addEventListener("click", sendChat);
    document.getElementById("chatInput").addEventListener("keydown", function (e) {
      if (e.key === "Enter") { e.preventDefault(); sendChat(); }
    });
    Array.prototype.forEach.call(document.querySelectorAll(".suggestchip"), function (el) {
      el.addEventListener("click", function () {
        document.getElementById("chatInput").value = el.getAttribute("data-q");
        sendChat();
      });
    });

    bindNav();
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
      renderHome(d);
    })
    .catch(function () {
      renderError("Ma'lumotlarni yuklab bo'lmadi. Qayta urinib ko'ring.");
    });
})();
