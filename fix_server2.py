p = "server.py"
s = open(p, encoding="utf-8").read()

OLD = '''        ctype = "text/html"
        if fp.endswith(".js"):
            ctype = "application/javascript"
        elif fp.endswith(".css"):
            ctype = "text/css"'''

NEW = '''        ctype = "text/html"
        if fp.endswith(".js"):
            ctype = "application/javascript"
        elif fp.endswith(".css"):
            ctype = "text/css"
        elif fp.endswith(".jpg") or fp.endswith(".jpeg"):
            ctype = "image/jpeg"
        elif fp.endswith(".png"):
            ctype = "image/png"'''

if OLD not in s:
    raise SystemExit("ANCHOR_NOT_FOUND")
s = s.replace(OLD, NEW, 1)
open(p, "w", encoding="utf-8").write(s)
print("SERVER2_PATCH_DONE")
