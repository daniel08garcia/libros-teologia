# ſ leída como f: si la forma con s aparece al menos 3 veces más que la forma con f (en este libro y en un corpus de
# referencia, p. ej. la Pars I ya corregida), la forma con f es error. Uso:
#   python voetius-fs.py <trabajo> <referencia.txt> [--aplicar] [--excepto palabra,palabra]
import glob, re, sys, os, itertools, collections
T, REF = sys.argv[1], sys.argv[2]; AP = '--aplicar' in sys.argv
EXC = set(sys.argv[sys.argv.index('--excepto') + 1].split(',')) if '--excepto' in sys.argv else set()
W = re.compile(r'[A-Za-zÀ-ÿæœÆŒ]+')
fs = sorted(glob.glob(os.path.join(T, 'texto', 'p*.txt')))
textos = {f: open(f, encoding='utf-8').read() for f in fs}
c = collections.Counter()
for t in list(textos.values()) + [open(REF, encoding='utf-8').read()]:
    c.update(W.findall(t))
cambio = {}
for w, n in c.items():
    if 'f' not in w or w in EXC: continue
    pos = [i for i, ch in enumerate(w) if ch == 'f']
    mejor = None
    for k in range(1, len(pos) + 1):
        for comb in itertools.combinations(pos, k):
            v = ''.join('s' if i in comb else ch for i, ch in enumerate(w))
            if c[v] >= 3 * n and c[v] >= 3 and (mejor is None or c[v] > c[mejor]): mejor = v
    if mejor: cambio[w] = mejor
tot = 0
for w, v in sorted(cambio.items()):
    k = sum(len(re.findall(r'(?<![A-Za-zÀ-ÿæœ])' + w + r'(?![A-Za-zÀ-ÿæœ])', t)) for t in textos.values())
    if k: print('%s -> %s  (%d / %d) en el libro: %d' % (w, v, c[w], c[v], k)); tot += k
print('formas:', len(cambio), 'apariciones en el libro:', tot)
if AP:
    for f, t in textos.items():
        t2 = W.sub(lambda m: cambio.get(m.group(), m.group()), t)
        if t2 != t: open(f, 'w', encoding='utf-8').write(t2)
