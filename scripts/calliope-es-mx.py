#!/usr/bin/env python3
"""Derives Spanish (Mexico) pages from the Spanish (Spain) ones.

    scripts/calliope-es-mx.py [--dry]

l10n/es/ is the reference. For every page the differences of Mexico are applied:
- block references ``||cat:text||``: the block texts of Microsoft's es-MX translation where
  they differ from the ones of the Spanish editor (e.g. "Ciclos" instead of "Bucles",
  "establecer ... en la posición" instead of "fijar ... posición a")
- prose: Mexican words (computadora, celular, ...)
Only pages that come out different are written to l10n/es-mx/ (the worker and docs-l10n.js
look there first and then in l10n/es/); pages of l10n/es-mx/ that are no longer different
are removed. Code blocks are not touched.
"""
import os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, "l10n", "es")
DST = os.path.join(REPO, "l10n", "es-mx")

# inside ||...|| (block texts of the es-MX editor), applied in order
REF = [
    (r"^(\s*)Bucles(\s*)$", r"\1Ciclos\2"), (r"^(\s*)bucles(\s*)$", r"\1ciclos\2"),
    (r"^(\s*)Matemática(\s*)$", r"\1Matemáticas\2"),
    (r"^(\s*)Mando(\s*)$", r"\1Controles\2"),
    (r"^(\s*)Puntuación(\s*)$", r"\1Puntaje\2"),
    (r"obtener valor aleatorio de", "obtener valor al azar de"),
    (r"eliminar el primer valor de", "eliminar primer valor de"),
    (r"encontrar índice de", "buscar índice de"),
    (r"añadir valor", "agregar valor"),
    (r"escoger al azar de (\S+) a ", r"elegir al azar entre \1 y "),
    (r"escoger al azar", "elegir al azar"),
    (r"\[bajar\]", "[abajo]"), (r"\[subir\]", "[arriba]"),
    (r"\bliberado\b", "soltado"),
    (r"con un efecto de", "con efecto"),
    (r"duración de vida", "duración"),
    (r"fijar (\S+) posición a\b", r"establecer \1 en la posición"),
    (r"fijar posición de (\S+) a\b", r"establecer \1 en la posición"),
    (r"fijar (\S+) velocidad a\b", r"ajustar la velocidad de \1 a"),
    (r"fijar (\S+) permanecer en pantalla", r"establecer \1 permanecer en pantalla"),
    (r"fijar (\S+) sigue", r"establecer \1 sigue"),
    (r"fijar color de fondo a", "establecer color de fondo a"),
    (r"fijar imagen de fondo a", "establecer imagen de fondo a"),
    (r"fijar mapa de teselas a", "establecer mapa de baldosas a"),
    (r"\banimar\b", "anima"), (r"\bcuadros\b", "fotogramas"),
    (r"con botones", "con los botones"),
    (r"effecto", "efecto"),
    (r"(pantalla de inicio con efecto.*?) para ", r"\1 por "),
    (r"al actualizar el juego cada", "actualizar juego cada"),
    (r"cambiar vidas (?!por\b)", "cambiar vidas por "),
    (r"si no quedan vidas", "en la vida cero"),
    (r"fijar vidas a\b", "fijar vidas en"),
    (r"fijar puntaje a\b", "marcar puntaje en"),
    (r"golpea la pared", "golpea el muro"),
    (r"anchura de pantalla", "ancho de pantalla"),
    (r"se superpone(?: con)?\b", "coincide con"),
    (r"\bdel tipo\b", "de tipo"),
    (r"colocar (\S+) encima de (.+?) aleatorio", r"colocar aleatoriamente \1 encima de \2"),
    (r"nivel de luz", "nivel de iluminación"),
    (r"\bal iniciar\b(?! como)", "al inicio"),
]
# prose (outside code and block references): words of Mexico
PROSE = [
    (r"\b([Ee])l ordenador\b", lambda m: ("L" if m.group(1) == "E" else "l") + "a computadora"),
    (r"\b([Uu])n ordenador\b", r"\1na computadora"),
    (r"\b([Dd])el ordenador\b", r"\1e la computadora"),
    (r"\b([Aa])l ordenador\b", r"\1 la computadora"),
    (r"\b([Ll])os ordenadores\b", r"\1as computadoras"),
    (r"\bordenador(es)?\b", r"computadora\1"), (r"\bOrdenador(es)?\b", r"Computadora\1"),
    (r"\bmóvil(es)?\b", r"celular\1"),
    (r"\bcoche(s)?\b", r"carro\1"), (r"\bCoche(s)?\b", r"Carro\1"),
    (r"\bconducir\b", "manejar"),
    (r"\bpatata(s)?\b", r"papa\1"),
    (r"\bzumo\b", "jugo"),
    (r"\bgafas\b", "lentes"),
    (r"\bchulo\b", "genial"), (r"\bchula\b", "genial"), (r"\bchulos\b", "geniales"), (r"\bchulas\b", "geniales"),
    (r"\bcoger\b", "tomar"), (r"\bcoge\b", "toma"), (r"\bcoges\b", "tomas"), (r"\bCoge\b", "Toma"), (r"\bCoger\b", "Tomar"),
    (r"\bfichero(s)?\b", r"archivo\1"),
    (r"\bratón\b", "mouse"),
    (r"\bpuntuación\b", "puntaje"), (r"\bPuntuación\b", "Puntaje"),
    (r"\bpuntuaciones\b", "puntajes"),
    (r"\bcuenta atrás\b", "cuenta regresiva"), (r"\bCuenta atrás\b", "Cuenta regresiva"),
    (r"\bvídeo(s)?\b", r"video\1"),
    (r"\bmando\b", "control"), (r"\bMando\b", "Controles"),
    (r"\bvosotros\b", "ustedes"),
    (r"«([^»\n]*)»", r'"\1"'),
]

# pages of l10n/es-mx written by hand (Microsoft's es-MX names), not derived
MANUAL = {"projects.md"}

FENCE = re.compile(r"^(\s*)(```|~~~)")
REFSPAN = re.compile(r"\|\|([\w\-()]+:)?([^|\n]+)\|\|")


def convert_ref(m):
    cat, text = m.group(1) or "", m.group(2)
    for a, b in REF:
        text = re.sub(a, b, text)
    return "||" + cat + text + "||"


def convert_line(line):
    # keep inline code `...` untouched except block references inside it
    parts = re.split(r"(`[^`]*`)", line)
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 1:
            out.append(REFSPAN.sub(convert_ref, p))
            continue
        pieces = re.split(r"(\|\|[^|\n]+\|\||\]\([^)]*\)|https?://\S+)", p)
        for j, q in enumerate(pieces):
            if j % 2 == 1:
                out.append(REFSPAN.sub(convert_ref, q) if q.startswith("||") else q)
            else:
                for a, b in PROSE:
                    q = re.sub(a, b, q)
                out.append(q)
    return "".join(out)


def convert(text):
    out, fence = [], None
    for line in text.split("\n"):
        m = FENCE.match(line)
        if fence:
            out.append(line)
            if m and m.group(2) == fence:
                fence = None
            continue
        if m:
            fence = m.group(2)
            out.append(line)
            continue
        # skillmap/gallery data lines: only the visible values
        out.append(convert_line(line))
    return "\n".join(out)


def main():
    dry = "--dry" in sys.argv
    written, same = [], 0
    for root, _, files in os.walk(SRC):
        for f in files:
            if not f.endswith(".md"):
                continue
            src = os.path.join(root, f)
            rel = os.path.relpath(src, SRC)
            if rel in MANUAL:
                continue
            dst = os.path.join(DST, rel)
            text = open(src, encoding="utf-8").read()
            mx = convert(text)
            if mx == text:
                same += 1
                if os.path.exists(dst) and not dry:
                    os.remove(dst)
                continue
            written.append(rel)
            if not dry:
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                open(dst, "w", encoding="utf-8").write(mx)
    print("es-mx: %d pages differ, %d are the same as es" % (len(written), same))


if __name__ == "__main__":
    main()
