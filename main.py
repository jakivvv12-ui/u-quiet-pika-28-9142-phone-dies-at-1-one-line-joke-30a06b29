import os

TEXT = "My phone died at 1% mid-text, so my last words are 'on my w' — now I'm officially a missing person."

os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
