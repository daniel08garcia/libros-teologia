# Lee los leidos-*.txt («página<TAB>número<TAB>L/R») y muestra dónde cambia la diferencia
# página del PDF − página impresa (mediana de 9 lecturas, para tolerar errores de lectura).
# Cada cambio es un duplicado, una página que falta o un error de numeración del impreso:
# hay que mirarlo en la imagen y comprobar si el texto sigue de una página a otra.
# Uso: python temp/trabajo/voetius-desfase.py leidos-01-10.txt leidos-11-20.txt ...
import sys, re, statistics
filas = []
for f in sys.argv[1:]:
    for l in open(f, encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        m = re.match(r'(\d+)', c[1]) if len(c) > 1 else None
        if m: filas.append((int(c[0]), int(m.group(1))))
filas.sort()
dif = [p - n for p, n in filas]
previo = None
for i, (p, n) in enumerate(filas):
    m = statistics.median(dif[max(0, i - 4):i + 5])
    if m != previo:
        print(f'PDF {p} = impresa {n}: diferencia {m}'); previo = m
