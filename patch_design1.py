with open("webapp/style.css", encoding="utf-8") as f:
    src = f.read()

old = """.core{inset:36px; box-shadow:0 0 28px rgba(139,92,246,.85), 0 0 56px rgba(59,130,246,.5);}"""

new = """.core{inset:36px; box-shadow:0 0 28px rgba(139,92,246,.85), 0 0 56px rgba(59,130,246,.5); animation:breathe 2.6s ease-in-out infinite;}
@keyframes breathe{
  0%,100%{transform:scale(1); box-shadow:0 0 28px rgba(139,92,246,.75), 0 0 56px rgba(59,130,246,.45);}
  50%{transform:scale(1.07); box-shadow:0 0 42px rgba(139,92,246,1), 0 0 80px rgba(59,130,246,.75);}
}
.msg{animation:msgIn .28s ease-out;}
@keyframes msgIn{from{opacity:0; transform:translateY(8px);} to{opacity:1; transform:translateY(0);}}
.msgrow{display:flex; align-items:flex-end; gap:8px;}
.msgrow.user{justify-content:flex-end;}
.aiavatar{
  width:26px; height:26px; border-radius:50%; flex:0 0 auto;
  background:linear-gradient(135deg,var(--accentA),var(--accentB));
  box-shadow:0 0 10px rgba(139,92,246,.8);
  animation:breathe 2.6s ease-in-out infinite;
}
.typingdots{display:inline-flex; gap:4px; align-items:center; padding:3px 0;}
.typingdots span{
  width:6px; height:6px; border-radius:50%; background:var(--accentA);
  animation:dotbounce 1.1s infinite ease-in-out;
}
.typingdots span:nth-child(2){animation-delay:.15s;}
.typingdots span:nth-child(3){animation-delay:.3s;}
@keyframes dotbounce{0%,80%,100%{transform:translateY(0); opacity:.5;}40%{transform:translateY(-5px); opacity:1;}}
.suggestrow{display:flex; gap:8px; overflow-x:auto; padding:2px 2px 10px; -webkit-overflow-scrolling:touch;}
.suggestchip{
  flex:0 0 auto; padding:8px 13px; border-radius:20px; font-size:12.5px; white-space:nowrap;
  background:var(--bg2); border:1px solid var(--line); color:var(--text);
}
.suggestchip:active{background:rgba(139,92,246,.25);}
"""

assert old in src, "ANCHOR_NOT_FOUND"
src = src.replace(old, new)

with open("webapp/style.css", "w", encoding="utf-8") as f:
    f.write(src)

print("DESIGN1_DONE")
