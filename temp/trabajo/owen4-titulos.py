"""Portadillas del vol. 4 de Owen (Russell, 1826): cada obra con su título en un solo `## `.
Reemplaza el bloque de renglones cortos del comienzo de la página (hasta la primera línea en
blanco o hasta `## CHAP.`) por el título dado. Uso: python owen4-titulos.py [--aplicar]"""
import pathlib, sys

T = pathlib.Path(__file__).parent / 'ocr-owen-v4' / 'texto'
APLICAR = '--aplicar' in sys.argv

TITULOS = {
    15: '## A DISCOURSE OF THE WORK OF THE HOLY SPIRIT IN PRAYER: WITH A BRIEF INQUIRY INTO THE NATURE AND USE OF MENTAL PRAYER AND FORMS.',
    45: '## THE WORK OF THE HOLY SPIRIT IN PRAYER, AS THE SPIRIT OF GRACE AND SUPPLICATIONS; AND THE DUTY OF BELIEVERS THEREIN; WITH A BRIEF INQUIRY INTO THE NATURE AND USE OF MENTAL PRAYER, AND FORMS.',
    167: '## TWO DISCOURSES CONCERNING THE HOLY SPIRIT AND HIS WORK: THE ONE, OF THE SPIRIT AS A COMFORTER; THE OTHER, AS HE IS THE AUTHOR OF SPIRITUAL GIFTS.',
    401: '## OF THE DIVINE ORIGINAL, WITH THE AUTHORITY, SELF-EVIDENCING POWER, AND LIGHT OF THE HOLY SCRIPTURES.',
    459: '## OF THE INTEGRITY AND PURITY OF THE HEBREW AND GREEK TEXT OF THE SCRIPTURE: WITH CONSIDERATIONS ON THE PROLEGOMENA AND APPENDIX TO THE LATE BIBLIA POLYGLOTTA.',
    461: '## OF THE INTEGRITY AND PURITY OF THE HEBREW AND GREEK TEXT OF THE SCRIPTURE.',
    551: '## PRO SACRIS SCRIPTURIS ADVERSUS HUJUS TEMPORIS FANATICOS EXERCITATIONES APOLOGETICÆ QUATUOR.',
    555: '## PRO SACRIS SCRIPTURIS ADVERSUS HUJUS TEMPORIS FANATICOS.',
}
# "## CHAP. I. A DISCOURSE ..." -> título de la obra y luego "## CHAP. I."
SEPARAR = {
    173: ('## CHAP. I. A DISCOURSE On the HOLY SPIRIT AS A COMFORTER.', '## A DISCOURSE ON THE HOLY SPIRIT AS A COMFORTER.\n\n## CHAP. I.'),
    253: ('## CHAP. I. A DISCOURSE Of SPIRITUAL GIFTS.', '## A DISCOURSE OF SPIRITUAL GIFTS.\n\n## CHAP. I.'),
}

for p, tit in TITULOS.items():
    f = T / f'p{p:04d}.txt'
    lineas = f.read_text(encoding='utf-8').split('\n')
    n = 0
    while n < len(lineas) and lineas[n].strip() and not lineas[n].startswith('## ') \
            and len(lineas[n]) < 120 and not lineas[n].startswith('Ἐρευνᾶτε'):
        n += 1
    print(f'p{p:04d}: {" | ".join(lineas[:n])}  ->  {tit}')
    nuevo = '\n'.join([tit, ''] + lineas[n:]).replace('\n\n\n', '\n\n')
    if APLICAR:
        with open(f, 'w', encoding='utf-8', newline='\n') as h: h.write(nuevo)
for p, (viejo, nuevo) in SEPARAR.items():
    f = T / f'p{p:04d}.txt'
    s = f.read_text(encoding='utf-8')
    if viejo not in s: print(f'  p{p:04d}: no encontré el título'); continue
    print(f'p{p:04d}: {viejo} -> {nuevo!r}')
    if APLICAR:
        with open(f, 'w', encoding='utf-8', newline='\n') as h: h.write(s.replace(viejo, nuevo, 1))
