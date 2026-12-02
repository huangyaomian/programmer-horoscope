import os

TEXT = "The stars advise against a Friday deploy — so naturally, you will ship it at 4:59 p.m. and spend the weekend refreshing the dashboards."

assert 1 <= len(TEXT) <= 159, len(TEXT)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
