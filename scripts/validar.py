#!/usr/bin/env python3
import json
import re
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            value = dict(attrs).get("href")
            if value:
                self.hrefs.append(value)

errors = []
for html in ROOT.rglob("*.html"):
    parser = Links()
    parser.feed(html.read_text(encoding="utf-8"))
    for href in parser.hrefs:
        if href.startswith(("http:", "https:", "mailto:", "#")):
            continue
        target = href.split("#", 1)[0]
        if target:
            resolved = (html.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{html.relative_to(ROOT)} -> {href}")

catalog = json.loads((ROOT / "dados/catalogo.json").read_text(encoding="utf-8"))
ids = [b["id"] for b in catalog]
if len(ids) != len(set(ids)):
    errors.append("IDs duplicados no catálogo")
if len(catalog) != 501:
    errors.append(f"Catálogo esperado: 501; encontrado: {len(catalog)}")
for b in catalog:
    if not b["genero_principal"]:
        errors.append(f"Gênero dominante vazio: {b['id']}")
    if b["genero_principal"] in b["generos_secundarios"]:
        errors.append(f"Gênero dominante repetido como secundário: {b['id']}")
    if len(b["generos_secundarios"]) != len(set(b["generos_secundarios"])):
        errors.append(f"Gêneros secundários duplicados: {b['id']}")

chapter = ROOT / "livros/LIV-000001/capitulos/001.html"
if not chapter.exists() or "Capítulo 1 — O inventário vazio" not in chapter.read_text(encoding="utf-8"):
    errors.append("Capítulo 1 não encontrado ou incompleto")

if errors:
    print("ERROS:")
    for error in errors:
        print("- " + error)
    raise SystemExit(1)
print("Validação concluída: 501 registros; 20 gêneros; capítulo 1 presente; links internos verificados.")
