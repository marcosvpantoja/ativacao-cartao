"""Confere se todo link local (md, html, css) aponta para um arquivo que existe. Uso: python3 scripts/conferir_links.py"""
import os, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
PAD = [re.compile(r'\]\(([^)\s#]+)(?:#[^)\s]*)?\)'), re.compile(r'(?:href|src)=["\']([^"\'#]+)'), re.compile(r'url\(([^)]+)\)')]
ruins = []; total = 0
arqs = [p for p in list((RAIZ / "docs").rglob("*")) + [RAIZ / "README.md"] if p.suffix in (".md", ".html", ".css")]
for p in arqs:
    t = p.read_text(encoding="utf-8")
    if p.suffix == ".md": t = re.sub(r"```.*?```", "", t, flags=re.S)
    for pad in PAD:
        for m in pad.finditer(t):
            a = m.group(1).strip("'\"")
            if re.match(r"^(https?:|mailto:|tel:|data:|#)", a) or "${" in a or a.startswith("'+") or "+" in a: continue
            total += 1
            alvo = (p.parent / a.split("?")[0]).resolve()
            if not alvo.exists(): ruins.append((str(p.relative_to(RAIZ)), a))
print("links conferidos:", total, "| quebrados:", len(ruins))
for r in ruins: print("  ", r[0], "->", r[1])
sys.exit(1 if ruins else 0)
