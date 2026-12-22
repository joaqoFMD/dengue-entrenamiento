#!/usr/bin/env python3
"""Genera docs/ (la PWA) a partir de src/app.html. Uso: python3 scripts/build.py"""
import hashlib, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
s = (R / "src/app.html").read_text(encoding="utf-8")
def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
s = re.sub(r'<script type="module">.*?</script>\n?', "", s, flags=re.S)   # solo sirve dentro de claude.ai
s = re.sub(r'<meta name="claude:[^>]*>\n?', "", s)
s = re.sub(r"<title>.*?</title>", "<title>Dengue: entrenamiento clínico</title>", s)
once("</head>", (R / "src/pwa-head.html").read_text(encoding="utf-8") + "</head>")
once("</body>", (R / "src/pwa-body.html").read_text(encoding="utf-8") + "</body>")
(R / "docs/index.html").write_text(s, encoding="utf-8")
h = hashlib.sha256()
for f in ["index.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "icon-maskable-512.png"]:
    h.update((R / "docs" / f).read_bytes())
sw = (R / "src/sw.js").read_text(encoding="utf-8")
h.update(sw.encode())
(R / "docs/sw.js").write_text(sw.replace("__BUILD__", h.hexdigest()[:12]), encoding="utf-8")
print("build", h.hexdigest()[:12])
