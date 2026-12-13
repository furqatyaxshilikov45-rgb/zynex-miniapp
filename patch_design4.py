with open("webapp/style.css", encoding="utf-8") as f:
    src = f.read()

old1 = '''.ringled{
  position:absolute; inset:0; border-radius:50%;
  background:conic-gradient(from 0deg, rgba(139,92,246,.22) 0%, var(--accentA) 12%, #fff 18%, var(--accentB) 24%, rgba(139,92,246,.22) 40%, rgba(139,92,246,.22) 100%);
  -webkit-mask:radial-gradient(farthest-side, transparent calc(100% - 8px), #000 calc(100% - 8px));
  mask:radial-gradient(farthest-side, transparent calc(100% - 8px), #000 calc(100% - 8px));
  animation:spin 2.6s linear infinite;
  filter:drop-shadow(0 0 10px var(--accentA)) drop-shadow(0 0 20px var(--accentB));
}
.ringled2{
  position:absolute; inset:18px; border-radius:50%;
  background:conic-gradient(from 200deg, rgba(59,130,246,.22) 0%, var(--accentB) 14%, #fff 20%, var(--accentA) 26%, rgba(59,130,246,.22) 42%, rgba(59,130,246,.22) 100%);
  -webkit-mask:radial-gradient(farthest-side, transparent calc(100% - 6px), #000 calc(100% - 6px));
  mask:radial-gradient(farthest-side, transparent calc(100% - 6px), #000 calc(100% - 6px));
  animation:spin 1.8s linear infinite reverse;
  filter:drop-shadow(0 0 8px var(--accentA)) drop-shadow(0 0 16px var(--accentB));
}'''

new1 = '''.ringled{
  position:absolute; inset:0; border-radius:50%;
  background:conic-gradient(from 0deg, #ff355e 0%, #ff9a00 16%, #fff200 32%, #39ff14 48%, #00c3ff 64%, #b967ff 80%, #ff355e 100%);
  -webkit-mask:radial-gradient(farthest-side, transparent calc(100% - 8px), #000 calc(100% - 8px));
  mask:radial-gradient(farthest-side, transparent calc(100% - 8px), #000 calc(100% - 8px));
  animation:spin 2.6s linear infinite, hueshift 3s linear infinite;
}
.ringled2{
  position:absolute; inset:18px; border-radius:50%;
  background:conic-gradient(from 200deg, #00c3ff 0%, #b967ff 16%, #ff355e 32%, #ff9a00 48%, #fff200 64%, #39ff14 80%, #00c3ff 100%);
  -webkit-mask:radial-gradient(farthest-side, transparent calc(100% - 6px), #000 calc(100% - 6px));
  mask:radial-gradient(farthest-side, transparent calc(100% - 6px), #000 calc(100% - 6px));
  animation:spin 1.8s linear infinite reverse, hueshift 3s linear infinite reverse;
}
@keyframes hueshift{
  from{filter:hue-rotate(0deg) drop-shadow(0 0 10px rgba(255,255,255,.5)) drop-shadow(0 0 18px rgba(255,255,255,.3));}
  to{filter:hue-rotate(360deg) drop-shadow(0 0 10px rgba(255,255,255,.5)) drop-shadow(0 0 18px rgba(255,255,255,.3));}
}
.heroSmall{padding:16px 16px 14px;}
.chatwrapHome{height:calc(100vh - 460px); min-height:220px;}'''

assert old1 in src, "ANCHOR_NOT_FOUND"
src = src.replace(old1, new1)

with open("webapp/style.css", "w", encoding="utf-8") as f:
    f.write(src)

print("DESIGN4_DONE")
