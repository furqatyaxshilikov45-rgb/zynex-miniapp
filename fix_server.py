p = "server.py"
s = open(p, encoding="utf-8").read()

OLD = '''    return {
        "name": (uu.get("name", "") + " " + uu.get("surname", "")).strip(),
        "balance_fmt": "{:,}".format(uu.get("balance", 0)).replace(",", " "),
        "tarif_name": t.get("name", code),
        "limit_txt": "cheksiz" if not t.get("limit") else str(t["limit"]),
        "qolgan_txt": qolgan_txt,
        "tariflar": tariflar,
    }'''

NEW = '''    return {
        "name": (uu.get("name", "") + " " + uu.get("surname", "")).strip(),
        "balance_fmt": "{:,}".format(uu.get("balance", 0)).replace(",", " "),
        "zyn_fmt": "{:,}".format(uu.get("zyn", 0)).replace(",", " "),
        "premium": code != "bepul",
        "tarif_name": t.get("name", code),
        "limit_txt": "cheksiz" if not t.get("limit") else str(t["limit"]),
        "qolgan_txt": qolgan_txt,
        "tariflar": tariflar,
    }'''

if OLD not in s:
    raise SystemExit("ANCHOR_NOT_FOUND")
s = s.replace(OLD, NEW, 1)
open(p, "w", encoding="utf-8").write(s)
print("SERVER_PATCH_DONE")
