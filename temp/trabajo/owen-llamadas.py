"""Renumera las llamadas de nota con letras o símbolos ([a], [k], [°], [*], [†]) a [1], [2]...
por página, en el orden en que aparecen en el cuerpo. Las notas (después de ---NOTAS---)
reciben el mismo número. Solo toca las páginas que tienen alguna llamada no numérica.

Uso: python owen-llamadas.py <trabajo> [--desde N] [--hasta N] [--aplicar]
Sin --aplicar solo lista los cambios.
"""
import re, sys, pathlib

args = sys.argv[1:]
trabajo = pathlib.Path(args[0])
aplicar = '--aplicar' in args
desde = int(args[args.index('--desde') + 1]) if '--desde' in args else 0
hasta = int(args[args.index('--hasta') + 1]) if '--hasta' in args else 99999

# Llamada: corchetes con 1-2 letras, un símbolo, o un número.
LLAMADA = re.compile(r'\[([0-9]{1,3}|[a-zA-Z]|[*†‡§¶°|]{1,2})\]')
NO_NUM = re.compile(r'\[([a-zA-Z]|[*†‡§¶°|]{1,2})\]')

cambiadas = 0
for f in sorted((trabajo / 'texto').glob('p*.txt')):
    n = int(f.stem[1:])
    if not (desde <= n <= hasta):
        continue
    t = f.read_text(encoding='utf-8')
    if not NO_NUM.search(t):
        continue
    if '---NOTAS---' in t:
        cuerpo, notas = t.split('---NOTAS---', 1)
    else:
        cuerpo, notas = t, ''
    orden = []
    for m in LLAMADA.finditer(cuerpo):
        k = m.group(1)
        if k not in orden:
            orden.append(k)
    # notas cuya marca no aparece en el cuerpo: se agregan al final, en su orden
    for linea in notas.splitlines():
        m = re.match(r'\[([^\]]+)\]', linea.strip())
        if m and m.group(1) != 'sigue' and LLAMADA.fullmatch('[' + m.group(1) + ']') and m.group(1) not in orden:
            orden.append(m.group(1))
            print(f'  aviso {f.stem}: nota [{m.group(1)}] sin llamada en el cuerpo')
    mapa = {k: str(i + 1) for i, k in enumerate(orden)}
    nuevo_cuerpo = LLAMADA.sub(lambda m: '[' + mapa.get(m.group(1), m.group(1)) + ']', cuerpo)
    nuevas = []
    for linea in notas.splitlines():
        m = re.match(r'(\s*)\[([^\]]+)\](.*)', linea)
        if m and m.group(2) in mapa:
            linea = f'{m.group(1)}[{mapa[m.group(2)]}]{m.group(3)}'
        nuevas.append(linea)
    nuevo = nuevo_cuerpo + ('---NOTAS---' + '\n'.join(nuevas) if notas else '')
    if notas and t.endswith('\n') and not nuevo.endswith('\n'):
        nuevo += '\n'
    if nuevo != t:
        cambiadas += 1
        print(f'{f.stem}: ' + ', '.join(f'[{k}]→[{v}]' for k, v in mapa.items() if k != v))
        if aplicar:
            f.write_text(nuevo, encoding='utf-8')

print(f'Páginas {"cambiadas" if aplicar else "por cambiar"}: {cambiadas}')
