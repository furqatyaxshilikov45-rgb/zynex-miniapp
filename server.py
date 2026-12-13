import os
import re
import json
import hmac
import hashlib
import threading
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, parse_qsl

PORT = int(os.environ.get("PORT", "10000"))
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
SYNC_SECRET = os.environ.get("SYNC_SECRET", "")
GEMINI_KEY = os.environ.get("GEMINI_KEY", "")
AI_MODEL = os.environ.get("MODEL", "gemini-3.5-flash-lite")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEBAPP_DIR = os.path.join(BASE_DIR, "webapp")
DATA_FILE = os.path.join(BASE_DIR, "cache.json")

LOCK = threading.Lock()
DATA = {"users": {}, "tariffs": {}, "tnames": [], "updated": None}

def load_cache():
    global DATA
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            DATA = json.load(f)
    except Exception:
        pass

def save_cache():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(DATA, f)
    except Exception:
        pass

load_cache()

def verify_initdata(init_data, token):
    try:
        pairs = parse_qsl(init_data, keep_blank_values=True)
    except Exception:
        return False, None
    data = dict(pairs)
    recv_hash = data.pop("hash", None)
    if not recv_hash:
        return False, None
    check_string = "\n".join(sorted(k + "=" + v for k, v in data.items()))
    secret_key = hmac.new(b"WebAppData", token.encode(), hashlib.sha256).digest()
    calc_hash = hmac.new(secret_key, check_string.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(calc_hash, recv_hash):
        return False, None
    return True, data

def tcfg(code):
    with LOCK:
        return DATA["tariffs"].get(code, DATA["tariffs"].get("bepul", {"name": "Bepul", "price": 0, "limit": 0, "features": []}))

def miniapp_payload(uid):
    with LOCK:
        uu = DATA["users"].get(str(uid))
        tnames = list(DATA["tnames"])
    if not uu:
        return {"error": "not_registered"}
    code = uu.get("tarif", "bepul")
    t = tcfg(code)
    exp = uu.get("tarif_exp")
    qolgan_txt = "-"
    if exp:
        try:
            expd = datetime.fromisoformat(exp)
            now = datetime.now(timezone.utc)
            if expd.tzinfo is None:
                expd = expd.replace(tzinfo=timezone.utc)
            d = (expd - now).days
            qolgan_txt = (str(d) + " kun") if d >= 0 else "Muddati tugagan"
        except Exception:
            pass
    elif code == "bepul":
        qolgan_txt = "cheksiz"
    tariflar = []
    for c in tnames:
        tt = tcfg(c)
        narx = "Bepul" if tt.get("price", 0) == 0 else str(tt["price"]) + " so'm/oy"
        tariflar.append({"name": tt.get("name", c), "price_txt": narx,
                          "features": tt.get("features", []), "current": c == code})
    return {
        "name": (uu.get("name", "") + " " + uu.get("surname", "")).strip(),
        "balance_fmt": "{:,}".format(uu.get("balance", 0)).replace(",", " "),
        "zyn_fmt": "{:,}".format(uu.get("zyn", 0)).replace(",", " "),
        "premium": code != "bepul",
        "tarif_name": t.get("name", code),
        "limit_txt": "cheksiz" if not t.get("limit") else str(t["limit"]),
        "qolgan_txt": qolgan_txt,
        "tariflar": tariflar,
    }

def call_gemini(history):
    url = "https://generativelanguage.googleapis.com/v1beta/models/" + AI_MODEL + ":generateContent"
    contents = []
    for m in history:
        role = "model" if m.get("role") == "ai" else "user"
        contents.append({"role": role, "parts": [{"text": m.get("text", "")}]})
    body = {
        "system_instruction": {"parts": [{"text": "Sen ZYNEX AI nomli foydali sun'iy intellekt yordamchisisan. Javoblaring qisqa, aniq va samimiy bo'lsin. Foydalanuvchi boshqa tilda yozmasa, o'zbek tilida javob ber."}]},
        "contents": contents,
        "generationConfig": {"maxOutputTokens": 800, "temperature": 0.8},
    }
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "x-goog-api-key": GEMINI_KEY}, method="POST")
    with urllib.request.urlopen(req, timeout=25) as r:
        res = json.loads(r.read().decode("utf-8"))
    return "".join(p.get("text", "") for p in res["candidates"][0]["content"]["parts"]).strip()[:3500]

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        if getattr(self, "_head_only", False):
            return
        try:
            self.wfile.write(data)
        except Exception:
            pass

    def do_HEAD(self):
        self._head_only = True
        try:
            self.do_GET()
        finally:
            self._head_only = False

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/me":
            qs = parse_qs(parsed.query)
            init_data = qs.get("initData", [""])[0]
            ok, data = verify_initdata(init_data, BOT_TOKEN)
            if not ok:
                return self._send(403, json.dumps({"error": "invalid_init_data"}))
            try:
                user = json.loads(data.get("user", "{}"))
                uid = user["id"]
            except Exception:
                return self._send(400, json.dumps({"error": "bad_user"}))
            return self._send(200, json.dumps(miniapp_payload(uid)))
        if parsed.path == "/healthz":
            return self._send(200, json.dumps({"ok": True}))
        path = parsed.path
        if path in ("/", "/app", "/app/"):
            path = "/index.html"
        elif path.startswith("/app/"):
            path = path[len("/app"):]
        fp = os.path.normpath(os.path.join(WEBAPP_DIR, path.lstrip("/")))
        if not fp.startswith(WEBAPP_DIR) or not os.path.isfile(fp):
            return self._send(404, b"Not found", "text/plain")
        ctype = "text/html"
        if fp.endswith(".js"):
            ctype = "application/javascript"
        elif fp.endswith(".css"):
            ctype = "text/css"
        elif fp.endswith(".jpg") or fp.endswith(".jpeg"):
            ctype = "image/jpeg"
        elif fp.endswith(".png"):
            ctype = "image/png"
        with open(fp, "rb") as f:
            return self._send(200, f.read(), ctype)

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/sync":
            secret = self.headers.get("X-Sync-Secret", "")
            if not SYNC_SECRET or secret != SYNC_SECRET:
                return self._send(403, json.dumps({"error": "forbidden"}))
            try:
                length = int(self.headers.get("Content-Length", "0"))
                body = self.rfile.read(length)
                payload = json.loads(body)
            except Exception as e:
                return self._send(400, json.dumps({"error": "bad_json", "detail": str(e)}))
            global DATA
            with LOCK:
                DATA = {
                    "users": payload.get("users", {}),
                    "tariffs": payload.get("tariffs", {}),
                    "tnames": payload.get("tnames", []),
                    "updated": datetime.now(timezone.utc).isoformat(),
                }
            save_cache()
            return self._send(200, json.dumps({"ok": True}))
        if parsed.path == "/api/chat":
            try:
                length = int(self.headers.get("Content-Length", "0"))
                body = self.rfile.read(length)
                payload = json.loads(body)
            except Exception:
                return self._send(400, json.dumps({"error": "bad_json"}))
            init_data = payload.get("initData", "")
            ok, data = verify_initdata(init_data, BOT_TOKEN)
            if not ok:
                return self._send(403, json.dumps({"error": "invalid_init_data"}))
            msg = (payload.get("message") or "").strip()
            if not msg:
                return self._send(400, json.dumps({"error": "empty_message"}))
            if not GEMINI_KEY:
                return self._send(500, json.dumps({"error": "no_key"}))
            history = payload.get("history") or []
            history = history[-12:]
            history.append({"role": "user", "text": msg})
            try:
                reply = call_gemini(history)
            except Exception as e:
                import traceback
                print("CHAT_ERROR:", repr(e), flush=True)
                import sys
                traceback.print_exc(file=sys.stdout)
                sys.stdout.flush()
                return self._send(502, json.dumps({"error": "ai_error", "detail": str(e)[:200]}))
            return self._send(200, json.dumps({"reply": reply}))
        return self._send(404, json.dumps({"error": "not_found"}))

if __name__ == "__main__":
    srv = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print("Mini-app server (Render) listening on port", PORT)
    srv.serve_forever()
