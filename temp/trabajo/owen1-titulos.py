"""Títulos del vol. 1 de Owen (Russell, 1826): memorias de Orme, apéndice y sermón fúnebre.
Uso: python owen1-titulos.py [--aplicar]   (sin --aplicar solo muestra los cambios)
Hace copia en texto-bak-titulos/ la primera vez que aplica."""
import pathlib, re, shutil, sys

T = pathlib.Path(__file__).parent / 'ocr-owen-v1' / 'texto'
APLICAR = '--aplicar' in sys.argv
cambios = []

def leer(p): return (T / f'p{p:04d}.txt').read_text(encoding='utf-8')
def escribir(p, s):
    cambios.append(p)
    if APLICAR:
        with open(T / f'p{p:04d}.txt', 'w', encoding='utf-8', newline='\n') as f: f.write(s)

def reemplazar(p, viejo, nuevo):
    s = leer(p)
    if viejo not in s:
        print(f'  p{p:04d}: no encontré {viejo[:60]!r}'); return
    escribir(p, s.replace(viejo, nuevo, 1))
    print(f'p{p:04d}: {viejo[:50]!r} -> {nuevo[:70]!r}')

if APLICAR:
    bak = T.parent / 'texto-bak-titulos'
    if not bak.exists(): shutil.copytree(T, bak)

# Portada del volumen: no va en el texto.
escribir(1, '[[en blanco]]\n'); print('p0001: portada del volumen -> [[en blanco]]')
# Portadilla de las memorias.
reemplazar(9, 'MEMOIRS\nOf\nTHE LIFE AND WRITINGS\nOf\nJOHN OWEN, D. D.',
           '## MEMOIRS OF THE LIFE AND WRITINGS OF JOHN OWEN, D. D.')
reemplazar(14, '## CHRONOLOGICAL LIST\n\nOF THE\n\nWORKS OF DR. OWEN,',
           '## CHRONOLOGICAL LIST OF THE WORKS OF DR. OWEN,')
# Poemas dentro del cap. VII.
reemplazar(159, '## AD PROTECTOREM.', '### AD PROTECTOREM.')
reemplazar(159, '## TO THE PROTECTOR.', '### TO THE PROTECTOR.')
# Apéndice.
reemplazar(379, '## APPENDIX,\n\nConsisting of\n\n## LETTERS, NOTES, ILLUSTRATIONS, &c.',
           '## APPENDIX, CONSISTING OF LETTERS, NOTES, ILLUSTRATIONS, &c.')
# Cartas: "## Letter N." + "## TO ..." -> un solo ###.
for p in range(379, 400):
    s = leer(p)
    n = re.sub(r'^## (Letter [IVXL]+\.)\n\n## (.+)$', r'### \1 \2', s, flags=re.M)
    if n != s:
        escribir(p, n); print(f'p{p:04d}: cartas unidas')
reemplazar(398, '## TO MR. WHITAKER.', '### TO MR. WHITAKER.')
reemplazar(398, '## TO HENRY CROMWELL,\n\n## Lord Lieutenant of Ireland.',
           '### TO HENRY CROMWELL, Lord Lieutenant of Ireland.')
# Notas e ilustraciones del apéndice.
for p, t in [(400, 'POSTHUMOUS WRITINGS.'), (404, 'PREFACES TO THE WORKS OF OTHERS.'),
             (414, 'FAMILY OF OWEN.'), (414, 'THE SYNOD OF DORT.'), (415, 'WESTMINSTER ASSEMBLY.'),
             (417, 'THE EARLY STATE OF INDEPENDENCY IN IRELAND.'),
             (420, 'THE EARLY STATE OF INDEPENDENCY IN SCOTLAND.'),
             (423, "OWEN'S SUCCESSORS IN COGGESHALL."), (424, "OWEN'S SUCCESSORS IN BURY STREET.")]:
    reemplazar(p, '## ' + t, '### ' + t)
# Sermón fúnebre: portadilla en un título; se quita el título repetido de la p. 427.
reemplazar(426, 'A\nFUNERAL SERMON[1]\nON\nDR. JOHN OWEN:\nBY\nDAVID CLARKSON, B. D.',
           '## A FUNERAL SERMON[1] ON DR. JOHN OWEN: BY DAVID CLARKSON, B. D.')
reemplazar(427, 'A\n## FUNERAL SERMON, &c.\n\n', '')

print(f'{"Aplicado" if APLICAR else "Por aplicar"}: {len(cambios)} cambios')
