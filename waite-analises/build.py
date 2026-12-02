#!/usr/bin/env python3
"""Gera index.html a partir de fonte.md + template.html.

Uso:  python3 build.py

- fonte.md      compilação das 21 cartas (texto-fonte + análise)
- template.html página com o marcador /*__DATA__*/
- ../img/thumbs miniaturas do Rider-Waite usadas nos cards

O index.html resultante é um arquivo único: dados, textos e miniaturas
vão embutidos, então ele abre sem servidor e funciona offline (só as
fontes vêm do Google Fonts; sem rede, caem nas fontes do sistema).
"""
import base64
import io
import json
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt
from PIL import Image

HERE = Path(__file__).resolve().parent
THUMBS = HERE.parent / "img" / "thumbs"
THUMB_WIDTH = 240

md = MarkdownIt("commonmark", {"html": False, "typographer": False})

SUITS = {
    "PAUS": ("paus", "Paus", "Wands"),
    "COPAS": ("copas", "Copas", "Cups"),
    "ESPADAS": ("espadas", "Espadas", "Swords"),
    "OUROS": ("ouros", "Ouros", "Pents"),
}

# Metadados que o texto não traz num formato extraível com segurança.
# "nucleo" copia literalmente a formulação final de cada entrada da fonte.
META = {
    1: dict(img="Wands03", stage="pre", conf="moderada-alta", kind="hipotese",
            nucleo="Capital já comprometido, implantado à distância, fora do controle direto."),
    2: dict(img="Wands07", stage="estrita", conf="moderada-alta", kind="nucleo",
            nucleo="Uma parte única sustentando posição vantajosa contra oposição numericamente superior, na qual o desfecho depende de decisividade e não de força."),
    3: dict(img="Wands09", stage="estrita", conf="moderada-alta", kind="nucleo",
            nucleo="Capacidade mantida em reserva, ainda não exercida — suficiência estabelecida, engajamento pendente."),
    4: dict(img="Wands14", stage="estrita", conf="moderada-alta", kind="nucleo",
            nucleo="Honestidade constante, cuja variação se dá no modo (afável vs. severo) e não na valência moral."),
    5: dict(img="Cups04", stage="estrita", conf="moderada-alta", kind="nucleo",
            nucleo="Algo de valor está presente e sendo oferecido, mas não se registra como tal — falha localizada por Waite na percepção, e não na oferta."),
    6: dict(img="Cups05", stage="estrita", conf="alta", kind="nucleo",
            nucleo="Transferência de algo entre detentores, estados ou gerações — da qual decorre, no ponto de origem, redução com remanescente."),
    7: dict(img="Cups07", stage="pre", conf="moderada-alta", kind="hipotese",
            nucleo="Não-substancialidade / falta de referente fixo."),
    8: dict(img="Cups08", stage="pre", conf="moderada-alta", kind="hipotese",
            nucleo="Revalorização: o que parecia importar não importava, ou vice-versa."),
    9: dict(img="Cups09", stage="transicao", conf="moderada", kind="hipotese",
            nucleo="Autossatisfação / autoavaliação interna de bem-estar como conteúdo específico."),
    10: dict(img="Cups10", stage="estrita", conf="moderada", kind="nucleo",
             nucleo="Condição completa e assentada — sem movimento ulterior em direção a nada."),
    11: dict(img="Cups14", stage="estrita", conf="moderada-alta", kind="nucleo",
             nucleo="Trato justo numa posição em que os interesses de outra pessoa estão nas suas mãos."),
    12: dict(img="Swords05", stage="estrita", conf="alta", kind="nucleo",
             nucleo="Subtração do que se detinha — posição, honra, concessão, integridade — sem eixo de reversão."),
    13: dict(img="Swords07", stage="estrita", conf="alta", kind="resultado",
             nucleo="Não existe núcleo único (resultado nulo declarado por Waite em m9)."),
    14: dict(img="Swords08", stage="estrita", conf="moderada", kind="resultado",
             nucleo="Não há núcleo substantivo único, mas um campo adverso delimitado."),
    15: dict(img="Swords09", stage="transicao", conf="moderada", kind="hipotese",
             nucleo="Processos ou expectativas falhos/interrompidos, sendo o sofrimento a resposta à interrupção."),
    16: dict(img="Swords14", stage="estrita", conf="alta", kind="nucleo",
             nucleo="Autoridade de decidir conferida pelo ofício, cuja moralidade não é garantida por ele."),
    17: dict(img="Pents02", stage="estrita", conf="alta", kind="resultado",
             nucleo="Não existe núcleo único (resultado nulo não declarado por Waite)."),
    18: dict(img="Pents05", stage="estrita", conf="alta", kind="resultado",
             nucleo="Primário (voz autoral): dificuldade material. Secundário (atribuído a outros cartomantes, não harmonizável): relações entre pessoas."),
    19: dict(img="Pents06", stage="estrita", conf="moderada-alta", kind="nucleo",
             nucleo="Posse presente do que satisfaz, contra querer o que não se tem."),
    20: dict(img="Pents08", stage="estrita", conf="moderada-alta", kind="nucleo",
             nucleo="Competência em exercício, cujo sentido é determinado pelo fim/destinatário a que está dirigida."),
    21: dict(img="Pents09", stage="estrita", conf="moderada", kind="nucleo",
             nucleo="Solidez — se a coisa é de fato o que aparenta ser."),
}

# Agrupamentos do "Quadro-Síntese" (itens 1 a 6 da fonte).
PATTERNS = [
    ("mecanismo", "Mecanismo explícito", [2, 16, 7, 8, 1]),
    ("hierarquia", "Hierarquia ou limite explícito", [3, 4, 18, 14, 12]),
    ("preserva", "Preservação na inversão", [20, 17, 5, 4, 16]),
    ("nulo", "Sem núcleo único", [18, 13, 17, 14]),
    ("popular", "Leitura popular refutada", [10, 19, 14, 4, 13, 12, 11, 3, 16, 21]),
    ("revisada", "Revisada no método", [10, 6, 13]),
]


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def thumb_data_uri(name):
    path = THUMBS / f"{name}.jpg"
    if not path.exists():
        print(f"aviso: miniatura ausente {path}", file=sys.stderr)
        return ""
    im = Image.open(path).convert("RGB")
    h = round(im.height * THUMB_WIDTH / im.width)
    im = im.resize((THUMB_WIDTH, h), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=74, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def strip_quote(block):
    """Remove os marcadores '> ' de um bloco citado (texto-fonte)."""
    out = []
    for line in block.splitlines():
        if line.startswith(">"):
            line = line[1:]
            if line.startswith(" "):
                line = line[1:]
        out.append(line)
    return "\n".join(out).strip()


def tag_code(html):
    """Rótulos curtos (m1, i2, P1…) não quebram; citações longas viram frase."""
    def sub(m):
        inner = m.group(1)
        cls = "id" if len(inner) <= 10 else "phrase"
        return f'<code class="{cls}">{inner}</code>'
    return re.sub(r"<code>(.*?)</code>", sub, html, flags=re.S)


def render(text):
    return tag_code(md.render(text.strip()))


def split_sections(body):
    """Divide o corpo de uma carta pelos cabeçalhos '### '."""
    parts = re.split(r"^### (.+)$", body, flags=re.M)
    sections = []
    for i in range(1, len(parts), 2):
        sections.append((parts[i].strip(), parts[i + 1].strip()))
    return sections


def plain(html):
    text = re.sub(r"<[^>]+>", " ", html)
    for a, b in (("&quot;", '"'), ("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&#39;", "'")):
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


def parenthetical(heading, drop=None):
    """Texto entre parênteses no fim do cabeçalho, já em HTML inline."""
    m = re.search(r"\((.+)\)\s*$", heading)
    if not m or m.group(1).strip() == drop:
        return ""
    return tag_code(md.renderInline(m.group(1)))


def main():
    src = (HERE / "fonte.md").read_text(encoding="utf-8")

    # Blocos de topo
    intro, rest = src.split("\n---\n", 1)
    nota_match = re.search(r"^## Nota Metodológica.*?$(.*?)^---$", rest, flags=re.M | re.S)
    nota = nota_match.group(1).strip() if nota_match else ""
    sintese_match = re.search(r"^## Quadro-Síntese.*?$(.*)", rest, flags=re.M | re.S)
    sintese = sintese_match.group(1).strip() if sintese_match else ""

    cards = []
    suit_blocks = re.split(r"^# [IVX]+\. (\w+) \(\w+\)$", rest, flags=re.M)
    for i in range(1, len(suit_blocks), 2):
        suit_key = suit_blocks[i]
        suit_id, suit_pt, _ = SUITS[suit_key]
        block = suit_blocks[i + 1]
        block = block.split("## Quadro-Síntese")[0]
        card_parts = re.split(r"^## (\d+)\. (.+?) \((.+?)\)\s*$", block, flags=re.M)
        for j in range(1, len(card_parts), 4):
            num = int(card_parts[j])
            name_en = card_parts[j + 1].strip()
            name_pt = card_parts[j + 2].strip()
            body = card_parts[j + 3].strip().rstrip("-").strip()
            meta = META[num]

            sources, analysis = [], None
            for heading, content in split_sections(body):
                if heading.startswith("Texto-fonte"):
                    label = "Bunning" if "Bunning" in heading else "Waite"
                    sources.append(dict(label=label, note=parenthetical(heading, drop=label),
                                        html=render(strip_quote(content))))
                else:
                    analysis = dict(note=parenthetical(heading), html=render(content))

            card = dict(
                n=num,
                id=slugify(name_en),
                en=name_en,
                pt=name_pt,
                suit=suit_id,
                suitPt=suit_pt,
                img=thumb_data_uri(meta["img"]),
                stage=meta["stage"],
                conf=meta["conf"],
                kind=meta["kind"],
                nucleo=meta["nucleo"],
                tags=[p[0] for p in PATTERNS if num in p[2]],
                sources=sources,
                analysis=analysis,
            )
            card["text"] = " ".join(
                [name_en, name_pt, meta["nucleo"], plain(analysis["html"] if analysis else "")]
                + [plain(s["html"]) for s in sources]
            )
            cards.append(card)

    expected = sorted(META)
    got = sorted(c["n"] for c in cards)
    if got != expected:
        sys.exit(f"erro: cartas lidas {got} ≠ esperadas {expected}")

    data = dict(
        intro=render(intro),
        nota=render(nota),
        sintese=render(sintese),
        patterns=[dict(id=p[0], label=p[1], cards=p[2]) for p in PATTERNS],
        cards=cards,
    )
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    template = (HERE / "template.html").read_text(encoding="utf-8")
    if "/*__DATA__*/" not in template:
        sys.exit("erro: marcador /*__DATA__*/ ausente no template")
    out = template.replace("/*__DATA__*/", "window.TAROT=" + payload + ";")
    (HERE / "index.html").write_text(out, encoding="utf-8")
    print(f"index.html: {len(cards)} cartas, {len(out) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
