#!/usr/bin/env python3
"""Confere tecnicamente as figuras animadas de docs/img/anim/*.svg, medindo cada texto no navegador (Chrome), com as fontes embutidas.

Para cada figura, no estado final da animação (e nos dois cartões, nas vitrines), acusa:
  - texto que CRUZA a borda de uma caixa (parte dentro, parte fora);
  - texto que ENCOSTA na borda de uma caixa (menos de 6 px de folga);
  - texto dentro de um losango que passa das bordas dele;
  - texto fora da margem da figura (menos de 14 px da borda);
  - dois textos que se SOBREPÕEM.
Sai com código 1 se houver qualquer problema.

Requer: Google Chrome.
Uso:    python3 scripts/conferir_figuras.py [nome.svg ...]
"""
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "docs" / "img" / "anim"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

JS = """<script>
const T=%s;
const svg=document.querySelector('svg');svg.pauseAnimations();svg.setCurrentTime(T);
document.getAnimations().forEach(a=>{a.pause();a.currentTime=T*1000});
function ef(el){let o=1;for(let e=el;e&&e.nodeType===1;e=e.parentNode){const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden')return 0;const v=parseFloat(s.opacity);o*=isNaN(v)?1:v}return o}
function R(e){const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}}
function dentro(p,poly){let c=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){const a=poly[i],b=poly[j];if((a[1]>p[1])!==(b[1]>p[1])&&p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0])c=!c}return c}
function rodar(){
  const sr=svg.getBoundingClientRect(),W=sr.width,H=sr.height,out=[];
  const textos=[...svg.querySelectorAll('text')].filter(t=>ef(t)>0.05&&t.textContent.trim()).map(t=>({t,b:R(t),s:t.textContent.trim().slice(0,46)}));
  const formas=[];
  for(const e of svg.querySelectorAll('rect,polygon')){
    if(ef(e)<0.05)continue;const b=R(e);
    if(e.tagName==='rect'&&b.w>=W-1&&b.h>=H-1)continue;           // fundo da figura
    if(b.w<30||b.h<18)continue;                                    // filetes, listras e pontas de seta
    formas.push({e,b,poly:e.tagName==='polygon'?[...e.points].map(p=>{const m=e.getScreenCTM();return [m.a*p.x+m.c*p.y+m.e-sr.left,m.b*p.x+m.d*p.y+m.f-sr.top]}):null});
  }
  for(const x of textos){
    const b=x.b,l=b.l-sr.left,r=b.r-sr.left,t=b.t-sr.top,bt=b.b-sr.top;
    if(l<14||r>W-14||t<6||bt>H-6)out.push('fora da margem: "'+x.s+'"');
    for(const f of formas){
      const fb=f.b,fl=fb.l-sr.left,fr=fb.r-sr.left,ft=fb.t-sr.top,fbt=fb.b-sr.top;
      const cruza=Math.min(r,fr)-Math.max(l,fl)>1&&Math.min(bt,fbt)-Math.max(t,ft)>1;
      if(!cruza)continue;
      if(f.poly){
        const cantos=[[l,t],[r,t],[r,bt],[l,bt]];
        if(!cantos.every(c=>dentro(c,f.poly)))out.push('passa das bordas do losango: "'+x.s+'"');
        continue}
      const folgaH=Math.min(l-fl,fr-r),folgaV=Math.min(t-ft,fbt-bt);
      if(l<fl||r>fr||t<ft-2||bt>fbt+2)out.push('CRUZA a borda da caixa ('+Math.round(fl)+','+Math.round(ft)+' '+Math.round(fb.w)+'x'+Math.round(fb.h)+'): "'+x.s+'"');
      else if(folgaH<6)out.push('encosta na borda ('+Math.round(folgaH)+'px de folga): "'+x.s+'"');
    }
  }
  for(let i=0;i<textos.length;i++)for(let j=i+1;j<textos.length;j++){
    const a=textos[i].b,c=textos[j].b;
    const ox=Math.min(a.r,c.r)-Math.max(a.l,c.l),oy=Math.min(a.b,c.b)-Math.max(a.t,c.t);
    if(ox>2&&oy>3)out.push('SOBREPÕE: "'+textos[i].s+'" com "'+textos[j].s+'"');
  }
  const p=document.createElement('pre');p.id='__r';p.textContent=JSON.stringify(out);document.body.appendChild(p)
}
document.fonts.ready.then(()=>setTimeout(rodar,300));
</script>"""


def tempos(svg):
    """Instantes em que a figura está inteira na tela: o fim da entrada, antes de a pausa final acabar."""
    if "cf1" in svg:  # vitrines: os dois cartões
        return [4.0, 10.0]
    m = re.findall(r"animation:a\d+ ([\d.]+)s (infinite|both)", svg)
    if not m:
        return [0.0]
    d, modo = float(m[0][0]), m[0][1]
    return [d - 1.2] if modo == "infinite" else [d + 0.5]


def conferir(arq):
    svg = arq.read_text(encoding="utf-8")
    problemas = []
    for t in tempos(svg):
        html = f"<!doctype html><meta charset=utf-8><body style='margin:0;background:#fff'>{svg}{JS % t}"
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "f.html"
            f.write_text(html, encoding="utf-8")
            try:
                r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={d}/perfil", "--virtual-time-budget=5000", "--dump-dom", f.as_uri()],
                                   capture_output=True, text=True, timeout=60)
            except subprocess.TimeoutExpired:
                problemas.append(f"(t={t}) o Chrome não respondeu em 60 s")
                continue
        m = re.search(r'<pre id="__r">(.*?)</pre>', r.stdout, re.S)
        if not m:
            problemas.append(f"(t={t}) não consegui medir a figura")
            continue
        for p in json.loads(m.group(1).replace("&quot;", '"').replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")):
            problemas.append(f"(t={t:g}s) {p}")
    return sorted(set(problemas))


def main():
    alvos = [PASTA / n for n in sys.argv[1:]] if len(sys.argv) > 1 else sorted(PASTA.glob("*.svg"))
    with ThreadPoolExecutor(max_workers=6) as ex:
        resultados = list(ex.map(conferir, alvos))
    total = 0
    for arq, pr in zip(alvos, resultados):
        total += len(pr)
        print(f"{'OK ' if not pr else 'ERRO'} {arq.name}")
        for p in pr:
            print("     ", p)
    print(f"\n{len(alvos)} figuras conferidas, {total} problemas", flush=True)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
