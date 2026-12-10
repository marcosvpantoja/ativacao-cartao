#!/usr/bin/env python3
"""Recorta a carta e o envelope de docs/6-pecas/index.html, em alta resolução e com fundo transparente.

Saída: docs/img/pecas/recortes/{carta-ben-frente, carta-ben-verso, carta-emp-frente, carta-emp-verso,
env-ben-fora, env-ben-dentro, env-emp-fora, env-emp-dentro}.png. Servem às vitrines animadas do README.

Requer: Google Chrome e pip install pillow
Uso:    python3 scripts/recortar_pecas.py
"""
import json
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
PAGINA = RAIZ / "docs" / "6-pecas" / "index.html"
SAIDA = RAIZ / "docs" / "img" / "pecas" / "recortes"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ESCALA = 1.6
MARGEM = 30  # folga da janela de captura

ALVOS = {
    "carta-ben-frente": ".papel.ben:not(.verso)", "carta-ben-verso": ".papel.ben.verso",
    "carta-emp-frente": ".papel.emp:not(.verso)", "carta-emp-verso": ".papel.emp.verso",
    "env-ben-fora": ".env.ben:not(.dentro)", "env-ben-dentro": ".env.dentro.ben",
    "env-emp-fora": ".env.emp:not(.dentro)", "env-emp-dentro": ".env.dentro.emp",
}

CSS = """<style>
html,body{background:transparent!important}
body *{visibility:hidden}
%s{visibility:visible!important}
.rot-int{display:none!important}
</style>"""

JS = """<script>
const A=%s;
function medir(){const o={};let max=0;for(const [k,s] of Object.entries(A)){const e=document.querySelector(s);
 if(!e){o[k]=null;continue}const r=e.getBoundingClientRect();o[k]=[r.left+scrollX,r.top+scrollY,r.width,r.height];max=Math.max(max,r.bottom+scrollY)}
 const p=document.createElement('pre');p.id='__b';p.textContent=JSON.stringify({caixas:o,altura:max});document.body.appendChild(p)}
document.fonts.ready.then(()=>setTimeout(medir,400));
</script>"""


def rodar(args):
    return subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", *args], capture_output=True, text=True)


def main():
    html = PAGINA.read_text(encoding="utf-8")
    seletores = ", ".join(f"{s}, {s} *" for s in ALVOS.values())
    base = html.replace("<head>", f"<head><base href='{PAGINA.parent.as_uri()}/'>", 1)
    medidor = base.replace("</head>", CSS % seletores + "</head>", 1).replace("</body>", JS % json.dumps(ALVOS) + "</body>", 1)
    SAIDA.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "medir.html"
        f.write_text(medidor, encoding="utf-8")
        saida = rodar(["--virtual-time-budget=6000", "--dump-dom", f.as_uri()]).stdout
        dados = json.loads(re.search(r"<pre id=\"__b\">(.*?)</pre>", saida, re.S).group(1).replace("&quot;", '"'))
        # uma captura por peça: ela é levada para o canto da janela, para o Chrome pintá-la inteira
        for nome, sel in ALVOS.items():
            x, y, w, h = dados["caixas"][nome]
            mover = (f"<style>html,body{{background:transparent!important}}body *{{visibility:hidden}}{sel},{sel} *{{visibility:visible!important}}"
                     f"{sel}{{position:fixed!important;left:{MARGEM}px!important;top:{MARGEM}px!important;margin:0!important;transform:none!important}}"
                     ".rot-int{display:none!important}</style>")
            pag = Path(d) / f"{nome}.html"
            pag.write_text(base.replace("</head>", mover + "</head>", 1), encoding="utf-8")
            png = Path(d) / f"{nome}.png"
            rodar([f"--screenshot={png}", f"--window-size={round(w + 2 * MARGEM)},{round(h + 2 * MARGEM)}", f"--force-device-scale-factor={ESCALA}",
                   "--default-background-color=00000000", "--virtual-time-budget=5000", pag.as_uri()])
            im = Image.open(png).convert("RGBA")
            m = round(MARGEM * ESCALA)  # corta rente à peça: a sombra é desenhada depois, no SVG
            im = im.crop((m, m, m + round(w * ESCALA), m + round(h * ESCALA)))
            im.save(SAIDA / f"{nome}.png", optimize=True)
            print(f"{nome:18s} {im.width}x{im.height}")


if __name__ == "__main__":
    main()
