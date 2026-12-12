p = "webapp/style.css"
s = open(p, encoding="utf-8").read()

OLD1 = "background:conic-gradient(from 0deg, transparent 0%, var(--accentA) 12%, #fff 18%, var(--accentB) 24%, transparent 40%, transparent 100%);"
NEW1 = "background:conic-gradient(from 0deg, rgba(139,92,246,.22) 0%, var(--accentA) 12%, #fff 18%, var(--accentB) 24%, rgba(139,92,246,.22) 40%, rgba(139,92,246,.22) 100%);"

OLD2 = "background:conic-gradient(from 200deg, transparent 0%, var(--accentB) 14%, #fff 20%, var(--accentA) 26%, transparent 42%, transparent 100%);"
NEW2 = "background:conic-gradient(from 200deg, rgba(59,130,246,.22) 0%, var(--accentB) 14%, #fff 20%, var(--accentA) 26%, rgba(59,130,246,.22) 42%, rgba(59,130,246,.22) 100%);"

if OLD1 not in s:
    raise SystemExit("ANCHOR1_NOT_FOUND")
if OLD2 not in s:
    raise SystemExit("ANCHOR2_NOT_FOUND")
s = s.replace(OLD1, NEW1, 1)
s = s.replace(OLD2, NEW2, 1)
open(p, "w", encoding="utf-8").write(s)
print("RING_FIX_DONE")
