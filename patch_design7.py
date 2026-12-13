with open("webapp/app.js", encoding="utf-8") as f:
    src = f.read()

old = '''    h += '<div class="hero heroSmall">';
    h += '<div class="orbit"><div class="ringled"></div><div class="ringled2"></div><div class="core"><img src="IMG_20261211_155634_856.jpg" alt="ZYNEX AI"></div></div>';'''

new = '''    h += '<div class="hero heroSmall">';
    h += '<div class="orbit"><div class="heroglow"></div><div class="ringled"></div><div class="ringled2"></div><div class="core"><img src="IMG_20261211_155634_856.jpg" alt="ZYNEX AI"></div></div>';'''

assert old in src, "ANCHOR_NOT_FOUND"
src = src.replace(old, new)

with open("webapp/app.js", "w", encoding="utf-8") as f:
    f.write(src)

print("DESIGN7_DONE")
