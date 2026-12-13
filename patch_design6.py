with open("webapp/style.css", encoding="utf-8") as f:
    src = f.read()

old1 = '''.chatinputrow{position:fixed; left:14px; right:14px; bottom:72px; display:flex; gap:8px; z-index:5;}
.chatinput{flex:1; padding:12px 14px; border-radius:14px; border:1px solid var(--line); background:var(--bg1); color:var(--text); font-size:14px; outline:none;}
.chatsend{width:44px; border:none; border-radius:14px; background:linear-gradient(135deg,var(--accentA),var(--accentB)); color:#fff; font-size:18px; font-weight:800;}'''

new1 = '''.chatinputin{display:flex; gap:8px; padding:10px; border-top:1px solid var(--line); background:rgba(255,255,255,.02);}
.chatinput{flex:1; padding:12px 14px; border-radius:14px; border:1px solid var(--line); background:var(--bg1); color:var(--text); font-size:14px; outline:none; box-shadow:0 0 0 rgba(139,92,246,0); transition:box-shadow .25s, border-color .25s;}
.chatinput:focus{border-color:var(--accentA); box-shadow:0 0 0 3px rgba(139,92,246,.22), 0 0 14px rgba(59,130,246,.35);}
.chatsend{width:44px; border:none; border-radius:14px; background:linear-gradient(135deg,var(--accentA),var(--accentB)); color:#fff; font-size:18px; font-weight:800; box-shadow:0 0 14px rgba(139,92,246,.55);}'''

assert old1 in src, "ANCHOR1_NOT_FOUND"
src = src.replace(old1, new1)

old2 = '''.chatwrapHome{height:calc(100vh - 460px); min-height:220px;}'''

new2 = '''.chatwrapHome{height:calc(100vh - 430px); min-height:260px; display:flex; flex-direction:column; padding:0;}
.chatwrapHome .chatmsgs{flex:1; min-height:0;}'''

assert old2 in src, "ANCHOR2_NOT_FOUND"
src = src.replace(old2, new2)

old3 = '''@keyframes hueshift{
  from{filter:hue-rotate(0deg) drop-shadow(0 0 10px rgba(255,255,255,.5)) drop-shadow(0 0 18px rgba(255,255,255,.3));}
  to{filter:hue-rotate(360deg) drop-shadow(0 0 10px rgba(255,255,255,.5)) drop-shadow(0 0 18px rgba(255,255,255,.3));}
}'''

new3 = '''@keyframes hueshift{
  from{filter:blur(.4px) saturate(.85) hue-rotate(0deg) drop-shadow(0 0 7px rgba(255,255,255,.55)) drop-shadow(0 0 22px rgba(255,255,255,.3)) drop-shadow(0 0 40px rgba(139,92,246,.25));}
  to{filter:blur(.4px) saturate(.85) hue-rotate(360deg) drop-shadow(0 0 7px rgba(255,255,255,.55)) drop-shadow(0 0 22px rgba(255,255,255,.3)) drop-shadow(0 0 40px rgba(139,92,246,.25));}
}
.heroglow{
  position:absolute; inset:-30px; border-radius:50%;
  background:radial-gradient(circle, rgba(139,92,246,.35), rgba(59,130,246,.15) 55%, transparent 75%);
  filter:blur(18px); animation:glowpulse 3.2s ease-in-out infinite; z-index:-1;
}
@keyframes glowpulse{0%,100%{opacity:.6; transform:scale(1);}50%{opacity:1; transform:scale(1.08);}}'''

assert old3 in src, "ANCHOR3_NOT_FOUND"
src = src.replace(old3, new3)

with open("webapp/style.css", "w", encoding="utf-8") as f:
    f.write(src)

print("DESIGN6_DONE")
