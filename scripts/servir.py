"""Serve docs/ em http://localhost:8765 e redireciona os endereços antigos (de antes da renumeração das pastas).
Uso: python3 scripts/servir.py [porta]"""
import sys, os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
DOCS = Path(__file__).resolve().parent.parent / "docs"
ANTIGOS = {"marca": "3-marca", "design-system": "4-design-system", "prototipo": "5-prototipo", "pecas": "6-pecas",
           "solucao": "2-solucao", "pesquisa": "1-descoberta", "etapas": "1-descoberta"}
class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=str(DOCS), **k)
    def do_GET(self):
        partes = self.path.lstrip("/").split("/", 1)
        if partes[0].split("?")[0].split("#")[0] in ANTIGOS:
            base = partes[0].split("?")[0].split("#")[0]
            resto = partes[1] if len(partes) > 1 else ""
            self.send_response(302); self.send_header("Location", "/%s/%s" % (ANTIGOS[base], resto)); self.end_headers(); return
        super().do_GET()
    def log_message(self, *a): pass
if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print("Servindo %s em http://localhost:%d" % (DOCS, porta))
    ThreadingHTTPServer(("127.0.0.1", porta), H).serve_forever()
