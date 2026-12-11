# Busca tramos duplicados del escaneo: páginas cuyo texto se parece mucho al de alguna de las 10 anteriores,
# y oraciones largas repetidas en todo el libro. Uso: python voetius-duplicados.py <trabajo> [libro.txt]
import glob, os, re, sys, difflib, collections
T = sys.argv[1]
pag = {}
for f in sorted(glob.glob(os.path.join(T, 'texto', 'p*.txt'))):
    t = open(f, encoding='utf-8').read().split('---NOTAS---')[0]
    pag[int(f[-8:-4])] = re.sub(r'\s+', ' ', re.sub(r'\[\[sigue\]\]|^#+ .*$', ' ', t, flags=re.M)).strip()
ns = sorted(pag)
def tejas(s):
    w = s.split()
    return set(' '.join(w[i:i + 5]) for i in range(len(w) - 4))
tj = {n: tejas(pag[n]) for n in ns}
for i, n in enumerate(ns):
    if len(tj[n]) < 40: continue
    for m in ns[max(0, i - 10):i]:
        if len(tj[m]) < 40: continue
        r = len(tj[n] & tj[m]) / min(len(tj[n]), len(tj[m]))
        if r > 0.2: print('PÁGINA p%04d comparte %.0f%% de su texto con p%04d' % (n, 100 * r, m))
if len(sys.argv) > 2:
    t = open(sys.argv[2], encoding='utf-8').read()
    oraciones = [o.strip() for o in re.split(r'(?<=[.;:?!])\s+', t) if len(o) > 120]
    c = collections.Counter(oraciones)
    for o, k in c.items():
        if k > 1: print('ORACIÓN x%d: %s' % (k, o[:120]))
