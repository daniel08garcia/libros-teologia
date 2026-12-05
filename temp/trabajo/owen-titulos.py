"""Títulos de la edición Russell de Owen (1826), para cualquier volumen.

Une los renglones de una portadilla de capítulo en un solo título:
    ## DIVINE NATURE / ## AND / ## PERSONALITY OF THE HOLY SPIRIT / ## PROVED AND VINDICATED. / ## CHAP. III.
 -> ## CHAP. III. DIVINE NATURE AND PERSONALITY OF THE HOLY SPIRIT PROVED AND VINDICATED.
Un "BOOK N." al comienzo del bloque queda como título propio. Los renglones cortos sin "## "
entre dos títulos (OF THE, CONCERNING THE, IN, A) se unen al bloque. Un "## " puesto en un
párrafo largo (más de 160 caracteres) se quita.

Uso: python owen-titulos.py <trabajo> [--aplicar]   (copia en texto-bak-titulos/ al aplicar)
"""
import pathlib, re, shutil, sys

trabajo = pathlib.Path(sys.argv[1]); T = trabajo / 'texto'
APLICAR = '--aplicar' in sys.argv
if APLICAR and not (trabajo / 'texto-bak-titulos').exists():
    shutil.copytree(T, trabajo / 'texto-bak-titulos')

CONECTOR = re.compile(r"^[A-Za-z'.,&]+( [A-Za-z'.,&]+){0,3}$")
CAP = re.compile(r'^(CHAP\.?|CHAPTER) [IVXLC]+\.?$', re.I)
LIBRO = re.compile(r'^BOOK [IVXLC]+\.?$', re.I)

def es_conector(p):
    return (not p.startswith('## ') and len(p) <= 30 and CONECTOR.match(p)
            and (p.isupper() or p.lower() in {'in', 'of', 'and', 'in and on', 'or', 'from', 'by the', 'of the', 'concerning the', 'a', 'the', 'with'}))

total = 0
for f in sorted(T.glob('p*.txt')):
    s = f.read_text(encoding='utf-8')
    cuerpo, sep, notas = s.partition('---NOTAS---')
    # títulos escritos sin línea en blanco entre sí: cada renglón "## " es un párrafo
    cuerpo = re.sub(r'\n(?=## )', '\n\n', cuerpo)
    cuerpo = re.sub(r'^(## [^\n]*)\n(?!\n)', r'\1\n\n', cuerpo, flags=re.M)
    cuerpo = re.sub(r'\n{3,}', '\n\n', cuerpo)
    pars = cuerpo.strip('\n').split('\n\n')
    out, i, cambios = [], 0, []
    while i < len(pars):
        p = pars[i].strip()
        if p.startswith('## ') and len(p) > 160:
            out.append(p[3:]); cambios.append('quitado ## de párrafo largo'); i += 1; continue
        if not p.startswith('## '):
            out.append(pars[i]); i += 1; continue
        bloque = [p[3:].strip()]; j = i + 1
        while j < len(pars):
            q = pars[j].strip()
            if q.startswith('## ') and len(q) <= 160:
                bloque.append(q[3:].strip()); j += 1
            elif es_conector(q) and j + 1 < len(pars) and pars[j + 1].strip().startswith('## '):
                bloque.append(q); j += 1
            else:
                break
        if len(bloque) == 1:
            out.append(pars[i]); i = j; continue
        libro = [b for b in bloque if LIBRO.match(b)]
        cap = [b for b in bloque if CAP.match(b)]
        resto = [b for b in bloque if not LIBRO.match(b) and not CAP.match(b)]
        nuevos = ['## ' + b for b in libro]
        tit = ' '.join(resto)
        if cap:
            nuevos.append('## ' + cap[0] + (' ' + tit if tit else ''))
        elif tit:
            nuevos.append('## ' + tit)
        out.extend(nuevos); cambios.append(' | '.join(bloque) + '  ->  ' + ' || '.join(nuevos))
        i = j
    if cambios:
        total += 1
        for c in cambios: print(f'{f.stem}: {c}')
        if APLICAR:
            with open(f, 'w', encoding='utf-8', newline='\n') as h:
                h.write('\n\n'.join(out) + '\n' + (sep + notas if sep else ''))
print(f'Páginas {"cambiadas" if APLICAR else "por cambiar"}: {total}')
