"""Portadas de las obras de Owen (Russell, 1826): pone el título de cada obra en un solo `## `.

Uso: python owen-portadas.py <archivo.py con PORTADAS> [--aplicar]
El archivo de datos define PORTADAS = {pagina: (trabajo, hasta, titulo)}: se reemplaza todo lo
que hay al comienzo de la página antes del texto `hasta` (None = el primer párrafo en blanco
que sigue a los renglones del título) por `titulo`. Y REEMPLAZOS = [(pagina, viejo, nuevo)].
Sin --aplicar solo muestra los cambios.
"""
import pathlib, sys, runpy

datos = runpy.run_path(sys.argv[1])
APLICAR = '--aplicar' in sys.argv
base = pathlib.Path(__file__).parent

def escribir(f, s):
    if APLICAR:
        with open(f, 'w', encoding='utf-8', newline='\n') as h: h.write(s)

for p, (trabajo, hasta, titulo) in datos.get('PORTADAS', {}).items():
    f = base / trabajo / 'texto' / f'p{p:04d}.txt'
    s = f.read_text(encoding='utf-8')
    if hasta is None:
        i = s.find('\n\n')
        i = len(s) if i < 0 else i
    else:
        i = s.find(hasta)
        if i < 0: print(f'  p{p:04d}: no encontré {hasta[:40]!r}'); continue
    viejo = s[:i].strip()
    print(f'p{p:04d}: {viejo[:70]!r}... -> {titulo[:70]}')
    escribir(f, titulo + '\n\n' + s[i:].lstrip('\n'))

for p, trabajo, viejo, nuevo in datos.get('REEMPLAZOS', []):
    f = base / trabajo / 'texto' / f'p{p:04d}.txt'
    s = f.read_text(encoding='utf-8')
    if viejo not in s: print(f'  p{p:04d}: no encontré {viejo[:50]!r}'); continue
    print(f'p{p:04d}: {viejo[:50]!r} -> {nuevo[:60]!r}')
    escribir(f, s.replace(viejo, nuevo, 1))
