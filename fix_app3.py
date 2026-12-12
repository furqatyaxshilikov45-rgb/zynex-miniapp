p = "webapp/app.js"
s = open(p, encoding="utf-8").read()

OLD = '''    h += '<div class="orbit"><div class="ring r1"></div><div class="ring r2"></div><div class="core"><img src="IMG_20261211_155634_856.jpg" alt="ZYNEX AI"></div></div>';'''
NEW = '''    h += '<div class="orbit"><div class="ringled"></div><div class="ringled2"></div><div class="core"><img src="IMG_20261211_155634_856.jpg" alt="ZYNEX AI"></div></div>';'''

if OLD not in s:
    raise SystemExit("ANCHOR_NOT_FOUND")
s = s.replace(OLD, NEW, 1)
open(p, "w", encoding="utf-8").write(s)
print("APP3_PATCH_DONE")
