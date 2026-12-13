with open("webapp/app.js", encoding="utf-8") as f:
    src = f.read()

old = '''    h += '<div class="chatwrap chatwrapHome">';
    h += '<div class="chatmsgs" id="chatMsgs"></div>';
    h += "</div>";

    h += '<div class="chatinputrow">';
    h += '<input type="text" id="chatInput" class="chatinput" placeholder="Xabar yozing...">';
    h += '<button class="chatsend" id="chatSend">\\u2192</button>';
    h += "</div>";'''

new = '''    h += '<div class="chatwrap chatwrapHome">';
    h += '<div class="chatmsgs" id="chatMsgs"></div>';
    h += '<div class="chatinputin">';
    h += '<input type="text" id="chatInput" class="chatinput" placeholder="Xabar yozing...">';
    h += '<button class="chatsend" id="chatSend">\\u2192</button>';
    h += "</div>";
    h += "</div>";'''

assert old in src, "ANCHOR_NOT_FOUND"
src = src.replace(old, new)

with open("webapp/app.js", "w", encoding="utf-8") as f:
    f.write(src)

print("DESIGN5_DONE")
