#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

GENRES = [
    ("Isekai", "isekai"),
    ("Fantasia épica", "fantasia-epica"),
    ("Fantasia urbana", "fantasia-urbana"),
    ("Cultivo e artes marciais", "cultivo-artes-marciais"),
    ("RPG e sistema", "rpg-sistema"),
    ("Aventura", "aventura"),
    ("Ação", "acao"),
    ("Artes marciais", "artes-marciais"),
    ("Mistério e investigação", "misterio-investigacao"),
    ("Suspense", "suspense"),
    ("Terror", "terror"),
    ("Ficção científica", "ficcao-cientifica"),
    ("Pós-apocalipse", "pos-apocalipse"),
    ("Sobrevivência", "sobrevivencia"),
    ("Romance", "romance"),
    ("Drama", "drama"),
    ("Comedia", "comedia"),
    ("Vida cotidiana", "vida-cotidiana"),
    ("Mitologia e lendas", "mitologia-lendas"),
    ("Regressão e viagem no tempo", "regressao-viagem-tempo"),
]

PREFIXES = [
    "O Arquivo", "A Cidade", "O Último", "A Ponte", "O Jardim",
    "A Casa", "O Caminho", "A Estrada", "A Luz", "O Nome",
    "A Carta", "O Reino", "A Ilha", "O Mapa", "A Escola",
    "O Relógio", "A Porta", "O Viajante", "A Voz", "A Estacao",
    "O Contador", "A Biblioteca", "O Guardiao", "A Prova", "O Testemunho",
]

SUFFIXES = [
    "que Ninguém Esperava", "das Memorias Partidas", "sem Rumo Certo",
    "quando a Chuva Parou", "de Maos Vazias", "do Horizonte Ausente",
    "para Além do Inventario", "do Dia Repetido", "sem Volta Marcada",
]

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))

def nav(prefix="../", active=None):
    return f"""<nav aria-label="Navegação principal">
<a href="{prefix}index.html">Início</a>
<a href="{prefix}generos.html">Gêneros</a>
<a href="{prefix}catalogo.html">Catálogo</a>
<a href="{prefix}sobre.html">Sobre</a>
</nav>"""

def head(title, css_path="css/estilo.css"):
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} — Biblioteca das Runas</title>
<link rel="stylesheet" href="{css_path}">
</head>
<body>"""

livro1 = {
    "id": "LIV-000001",
    "titulo": "O Último Arquivo das Runas",
    "formato": "livro",
    "genero_principal": "Fantasia épica",
    "generos_secundarios": ["Mistério e investigação", "Aventura", "Ação"],
    "status": "em producao",
    "capitulos_planejados": 100,
    "capitulos_escritos": 1,
    "capitulos_publicados": 1,
    "completa": False,
    "publicada": False,
    "sinopse": "Em Avarra, Tarin Vey encontra uma placa rúnica que responde a uma pergunta que ele ainda não fez e aponta para lembranças que uma instituição tentou apagar.",
    "pagina": "livros/LIV-000001/index.html",
}

catalog = [livro1]
for genre_index, (genre, slug) in enumerate(GENRES):
    for n in range(25):
        number = genre_index * 25 + n + 2
        lid = f"LIV-{number:06d}"
        title = f"{PREFIXES[n]} {genre} {SUFFIXES[(n + genre_index) % len(SUFFIXES)]}"
        secondary = []
        if n % 3 == 0:
            secondary = [GENRES[(genre_index + 1) % len(GENRES)][0], "Drama"]
        elif n % 3 == 1:
            secondary = ["Aventura", GENRES[(genre_index + 3) % len(GENRES)][0]]
        else:
            secondary = ["Mistério e investigação"]
        secondary = list(dict.fromkeys(x for x in secondary if x != genre))
        catalog.append({
            "id": lid,
            "titulo": title,
            "formato": "livro",
            "genero_principal": genre,
            "generos_secundarios": secondary,
            "status": "planejada",
            "capitulos_planejados": None,
            "capitulos_escritos": 0,
            "capitulos_publicados": 0,
            "completa": False,
            "publicada": False,
            "sinopse": f"Uma proposta narrativa de {genre.lower()} em que uma escolha pessoal transforma um conflito e suas consequências no centro da história.",
            "pagina": None,
        })

genres_data = []
for name, slug in GENRES:
    associated = [b for b in catalog if b["genero_principal"] == name or name in b["generos_secundarios"]]
    dominant = [b for b in catalog if b["genero_principal"] == name]
    genres_data.append({
        "nome": name,
        "slug": slug,
        "total_unico": len(associated),
        "dominante": len(dominant),
        "secundario": len([b for b in associated if name in b["generos_secundarios"]]),
    })

stats = {
    "obras_registradas": len(catalog),
    "obras_com_leitura": len([b for b in catalog if b["capitulos_publicados"] > 0]),
    "obras_planejadas": len([b for b in catalog if b["status"] == "planejada"]),
    "obras_em_producao": len([b for b in catalog if b["status"] == "em producao"]),
    "obras_em_revisao": 0,
    "obras_completas": 0,
    "obras_publicadas": 0,
    "capitulos_publicados": sum(b["capitulos_publicados"] for b in catalog),
}

(ROOT / "dados").mkdir(exist_ok=True)
(ROOT / "dados" / "catalogo.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")
(ROOT / "dados" / "generos.json").write_text(json.dumps(genres_data, ensure_ascii=False, indent=2), encoding="utf-8")
(ROOT / "dados" / "estatisticas.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

index = head("Inicio") + """
<header class="topo">
<h1>Biblioteca das Runas</h1>
<p>Livros originais em português brasileiro, publicados a partir de manuscritos integrais.</p>
</header>
""" + nav("", "inicio") + f"""
<main>
<section>
<h2>O acervo em texto</h2>
<p>A Biblioteca das Runas reúne ficção original em livro. Nenhuma ideia planejada é apresentada como leitura disponível.</p>
<p><a class="acao" href="generos.html">Explorar gêneros</a> <a href="catalogo.html">Todos os livros disponíveis para leitura</a></p>
</section>
<section>
<h2>Atualizados recentemente</h2>
<article><h3><a href="livros/LIV-000001/index.html">O Último Arquivo das Runas</a></h3><p>Capítulo 1 publicado. Em produção.</p></article>
</section>
<section>
<h2>Em produção — já é possível ler</h2>
<article><h3><a href="livros/LIV-000001/index.html">O Último Arquivo das Runas</a></h3><p>Fantasia épica — 1 capítulo publicado.</p></article>
</section>
<section class="planejado">
<h2>Projetos planejados</h2>
<p>{stats["obras_planejadas"]} ideias estão registradas nesta área. Elas não possuem capítulos e não podem ser lidas.</p>
<p><a href="catalogo.html#planejadas">Ver projetos planejados</a></p>
</section>
</main>
<footer><p>Acervo público, estático e baseado em conteúdo real publicado.</p></footer>
</body></html>
"""
(ROOT / "index.html").write_text(index, encoding="utf-8")

gpage = head("Gêneros") + """
<header class="topo"><h1>Gêneros</h1></header>
""" + nav("") + """
<main><section><h2>Os 20 gêneros oficiais</h2><ul class="grade">"""
for name, slug in GENRES:
    gpage += f'<li><a href="generos/{slug}.html">{esc(name)}</a></li>'
gpage += """</ul></section></main>
<footer><p>As combinações são geradas apenas a partir de registros existentes.</p></footer>
</body></html>"""
(ROOT / "generos.html").write_text(gpage, encoding="utf-8")

catalog_html = head("Catálogo") + """
<header class="topo"><h1>Catálogo</h1></header>
""" + nav("") + """
<main>
<section>
<h2>Livros disponíveis</h2>
<article>
<h3><a href="livros/LIV-000001/index.html">O Último Arquivo das Runas</a></h3>
<p><strong>Gênero dominante:</strong> Fantasia épica</p>
<p><strong>Gêneros secundários:</strong> Mistério e investigação; Aventura; Ação</p>
<p>Em produção — 1 de 100 capítulos publicados.</p>
</article>
</section>
<section id="planejadas">
<h2>Projetos planejados</h2>
<p>Estes registros são ideias editoriais, não livros disponíveis para leitura.</p>
<div class="lista-planejada">"""
for b in catalog[1:]:
    catalog_html += f'<article><h3>{esc(b["id"])} — {esc(b["titulo"])}</h3><p><strong>{esc(b["genero_principal"])}</strong> · Planejada · 0 capítulos</p><p>{esc(b["sinopse"])}</p></article>'
catalog_html += """</div>
</section>
</main>
<footer><p>Lista única: cada ID representa uma obra.</p></footer>
</body></html>"""
(ROOT / "catalogo.html").write_text(catalog_html, encoding="utf-8")

for name, slug in GENRES:
    dom = [b for b in catalog if b["genero_principal"] == name and b["status"] != "planejada"]
    sec = [b for b in catalog if name in b["generos_secundarios"] and b["status"] != "planejada"]
    planned = [b for b in catalog if b["genero_principal"] == name and b["status"] == "planejada"]
    (ROOT / "generos").mkdir(exist_ok=True)
    page = head(name, "../css/estilo.css") + f"""
<header class="topo"><h1>{esc(name)}</h1></header>
""" + nav("../") + f"""
<main>
<section><h2>Disponíveis para ler</h2>
"""
    if name == "Fantasia épica":
        page += '<article><h3><a href="../livros/LIV-000001/index.html">O Último Arquivo das Runas</a></h3><p>Gênero dominante. Em produção — 1 capítulo publicado.</p></article>'
    else:
        page += "<p>Nenhuma obra publicada neste gênero.</p>"
    page += "</section><section><h2>Gênero dominante</h2>"
    if dom:
        for b in dom:
            page += f'<article><h3>{esc(b["titulo"])}</h3></article>'
    else:
        page += "<p>Nenhuma obra publicada domina este gênero.</p>"
    page += "</section><section><h2>Também inclui este gênero</h2>"
    if sec:
        for b in sec:
            page += f'<article><h3>{esc(b["titulo"])}</h3><p>Gênero secundário neste registro.</p></article>'
    else:
        page += "<p>Nenhuma obra publicada inclui este gênero como secundário.</p>"
    page += f"""</section><section class="planejado"><h2>Ideias planejadas para este gênero</h2><p>{len(planned)} projetos sem capítulos publicados.</p><ul>"""
    for b in planned:
        page += f'<li><strong>{esc(b["titulo"])}</strong> — Planejada — sem botão “Ler”.</li>'
    page += "</ul></section></main><footer><p>Contagem única por ID.</p></footer></body></html>"
    (ROOT / "generos" / f"{slug}.html").write_text(page, encoding="utf-8")

(ROOT / "livros/LIV-000001/capitulos").mkdir(parents=True, exist_ok=True)
