with open("webapp/app.js", encoding="utf-8") as f:
    src = f.read()

old1 = '''  function chatBubble(m) {
    var cls = m.role === "ai" ? "msg msg-ai" : "msg msg-user";
    return '<div class="' + cls + '">' + esc(m.text).replace(/\\n/g, "<br>") + "</div>";
  }'''

new1 = '''  function chatBubble(m) {
    if (m.role === "ai") {
      return '<div class="msgrow ai"><div class="aiavatar"></div><div class="msg msg-ai">' + esc(m.text).replace(/\\n/g, "<br>") + "</div></div>";
    }
    return '<div class="msgrow user"><div class="msg msg-user">' + esc(m.text).replace(/\\n/g, "<br>") + "</div></div>";
  }'''

assert old1 in src, "ANCHOR1_NOT_FOUND"
src = src.replace(old1, new1)

old2 = '''    if (chatBusy) h += '<div class="msg msg-ai msg-typing">AI yozmoqda...</div>';'''

new2 = '''    if (chatBusy) h += '<div class="msgrow ai"><div class="aiavatar"></div><div class="msg msg-ai msg-typing"><span class="typingdots"><span></span><span></span><span></span></span></div></div>';'''

assert old2 in src, "ANCHOR2_NOT_FOUND"
src = src.replace(old2, new2)

old3 = '''    h += '<div class="chatwrap">';
    h += '<div class="chatmsgs" id="chatMsgs"></div>';
    h += "</div>";'''

new3 = '''    h += '<div class="suggestrow">';
    h += '<div class="suggestchip" data-q="Menga qisqa she\\'r yoz">\\u270D\\uFE0F She\\'r yoz</div>';
    h += '<div class="suggestchip" data-q="Quyidagini ingliz tiliga tarjima qil: ">\\uD83C\\uDF10 Tarjima qil</div>';
    h += '<div class="suggestchip" data-q="Menga foydali maslahat ber">\\uD83D\\uDCA1 Maslahat ber</div>';
    h += '<div class="suggestchip" data-q="Qiziqarli fakt ayt">\\u2728 Qiziqarli fakt</div>';
    h += "</div>";

    h += '<div class="chatwrap">';
    h += '<div class="chatmsgs" id="chatMsgs"></div>';
    h += "</div>";'''

assert old3 in src, "ANCHOR3_NOT_FOUND"
src = src.replace(old3, new3)

old4 = '''    document.getElementById("chatBack").addEventListener("click", function () { renderHome(lastD); });'''

new4 = '''    Array.prototype.forEach.call(document.querySelectorAll(".suggestchip"), function (el) {
      el.addEventListener("click", function () {
        document.getElementById("chatInput").value = el.getAttribute("data-q");
        sendChat();
      });
    });

    document.getElementById("chatBack").addEventListener("click", function () { renderHome(lastD); });'''

assert old4 in src, "ANCHOR4_NOT_FOUND"
src = src.replace(old4, new4)

with open("webapp/app.js", "w", encoding="utf-8") as f:
    f.write(src)

print("DESIGN2_DONE")
