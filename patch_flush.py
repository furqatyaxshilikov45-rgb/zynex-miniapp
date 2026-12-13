with open("server.py", encoding="utf-8") as f:
    src = f.read()

old = '''                print("CHAT_ERROR:", repr(e))
                traceback.print_exc()'''

new = '''                print("CHAT_ERROR:", repr(e), flush=True)
                import sys
                traceback.print_exc(file=sys.stdout)
                sys.stdout.flush()'''

assert old in src, "ANCHOR_NOT_FOUND"
src = src.replace(old, new)

with open("server.py", "w", encoding="utf-8") as f:
    f.write(src)

print("PATCH_FLUSH_DONE")
