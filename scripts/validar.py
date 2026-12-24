import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
errors = []

for relative in ("dados/generos.json", "dados/catalogo.json", "dados/estatisticas.json"):
    path = root / relative
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"JSON inválido: {relative}: {exc}")

generos = json.loads((root / "dados/generos.json").read_text(encoding="utf-8"))
catalogo = json.loads((root / "dados/catalogo.json").read_text(encoding="utf-8"))

if len(generos) != 20:
    errors.append(f"Esperados 20 gêneros; encontrados {len(generos)}")

ids = [obra["id"] for obra in catalogo]
duplicates = sorted({obra_id for obra_id in ids if ids.count(obra_id) > 1})
if duplicates:
    errors.append("IDs duplicados: " + ", ".join(duplicates))

for obra in catalogo:
    if obra["completa"] and (obra["capitulos_publicados"] < obra["capitulos_planejados"] or obra["capitulos_planejados"] == 0):
        errors.append(f"Obra marcada completa sem capítulos suficientes: {obra['id']}")
for html in root.rglob("*.html"):
    text = html.read_text(encoding="utf-8")
    if not text.lower().startswith("<!doctype html>"):
        errors.append(f"Doctype ausente: {html.relative_to(root)}")
    if "<script" in text.lower():
        errors.append(f"Script encontrado em página estática: {html.relative_to(root)}")
    for match in re.findall(r'(?:href|src)="([^"#][^"]*)"', text):
        if "://" in match or match.startswith("mailto:"):
            continue
        match = match.split("#", 1)[0]
        if not match:
            continue
        target = (html.parent / match).resolve()
        try:
            target.relative_to(root)
        except ValueError:
            continue
        if not target.exists():
            errors.append(f"Link interno quebrado: {html.relative_to(root)} -> {match}")

print("Validação da Biblioteca das Runas")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"OK: {len(generos)} gêneros, {len(catalogo)} obras cadastradas, HTML sem scripts obrigatórios.")
