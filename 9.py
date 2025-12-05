import sys, os
os.system("")  # habilita ANSI en algunas consolas
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass