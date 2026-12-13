import re

with open("server.py", encoding="utf-8") as f:
    src = f.read()

old = '''            try:
                reply = call_gemini(history)
            except Exception as e:
                return self._send(502, json.dumps({"error": "ai_error", "detail": str(e)[:200]}))'''

new = '''            try:
                reply = call_gemini(history)
            except Exception as e:
                import traceback
                print("CHAT_ERROR:", repr(e))
                traceback.print_exc()
                return self._send(502, json.dumps({"error": "ai_error", "detail": str(e)[:200]}))'''

assert old in src, "ANCHOR_NOT_FOUND"
src = src.replace(old, new)

with open("server.py", "w", encoding="utf-8") as f:
    f.write(src)

print("PATCH_DEBUG_DONE")
