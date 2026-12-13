with open("webapp/style.css", encoding="utf-8") as f:
    src = f.read()

old1 = '''.chatinputin{display:flex; gap:8px; padding:10px; border-top:1px solid var(--line); background:rgba(255,255,255,.02);}'''

new1 = '''.chatinputin{position:fixed; left:14px; right:14px; bottom:72px; display:flex; gap:8px; z-index:5;}'''

assert old1 in src, "ANCHOR1_NOT_FOUND"
src = src.replace(old1, new1)

old2 = '''.chatwrapHome{height:calc(100vh - 430px); min-height:260px; display:flex; flex-direction:column; padding:0;}
.chatwrapHome .chatmsgs{flex:1; min-height:0;}'''

new2 = '''.chatwrapHome{height:calc(100vh - 460px); min-height:220px;}'''

assert old2 in src, "ANCHOR2_NOT_FOUND"
src = src.replace(old2, new2)

with open("webapp/style.css", "w", encoding="utf-8") as f:
    f.write(src)

print("FIX2_DONE")
