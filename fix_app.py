p = "webapp/app.js"
s = open(p, encoding="utf-8").read()

OLD1 = '''    h += '<div class="hero">';
    h += '<div class="heroZ">Z</div>';
    h += '<div class="heroname">ZYNEX AI</div>';
    h += '<div class="herosub">Intellekt bilan birga rivojlan!</div>';
    h += "</div>";'''

NEW1 = '''    h += '<div class="hero">';
    h += '<div class="orbit"><div class="ring r1"></div><div class="ring r2"></div><div class="core">Z</div></div>';
    h += '<div class="heroname">ZYNEX AI</div>';
    h += '<div class="herosub">Intellekt bilan birga rivojlan!</div>';
    h += "</div>";'''

if OLD1 not in s:
    raise SystemExit("ANCHOR1_NOT_FOUND")
s = s.replace(OLD1, NEW1, 1)

OLD2 = "    app.innerHTML = h;"
NEW2 = '''    h += '<div class="navbar">';
    h += '<div class="navitem active" data-p="home"><div class="navicon">\\uD83C\\uDFE0</div><div class="navlabel">Bosh sahifa</div></div>';
    h += '<div class="navitem" data-p="vazifalar"><div class="navicon">\\u2705</div><div class="navlabel">Vazifalar</div></div>';
    h += '<div class="navitem" data-p="ai"><div class="navcenter">Z</div></div>';
    h += '<div class="navitem" data-p="dokon"><div class="navicon">\\uD83D\\uDECD\\uFE0F</div><div class="navlabel">Do&#39;kon</div></div>';
    h += '<div class="navitem" data-p="sozlama"><div class="navicon">\\u2699\\uFE0F</div><div class="navlabel">Sozlamalar</div></div>';
    h += "</div>";

    app.innerHTML = h;'''

if OLD2 not in s:
    raise SystemExit("ANCHOR2_NOT_FOUND")
s = s.replace(OLD2, NEW2, 1)

OLD3 = '''    Array.prototype.forEach.call(document.querySelectorAll(".gridcard"), function (el) {
      el.addEventListener("click", function () { toast("Tez orada ishga tushadi \\uD83D\\uDE80"); });
    });
  }'''

NEW3 = '''    Array.prototype.forEach.call(document.querySelectorAll(".gridcard"), function (el) {
      el.addEventListener("click", function () { toast("Tez orada ishga tushadi \\uD83D\\uDE80"); });
    });

    Array.prototype.forEach.call(document.querySelectorAll(".navitem"), function (el) {
      el.addEventListener("click", function () {
        if (el.getAttribute("data-p") !== "home") toast("Tez orada ishga tushadi \\uD83D\\uDE80");
      });
    });
  }'''

if OLD3 not in s:
    raise SystemExit("ANCHOR3_NOT_FOUND")
s = s.replace(OLD3, NEW3, 1)

open(p, "w", encoding="utf-8").write(s)
print("APP_PATCH_DONE")
