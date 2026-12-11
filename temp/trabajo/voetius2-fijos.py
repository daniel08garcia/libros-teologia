# Correcciones puntuales de la Pars II de Voetius (ocr-voetius-d2). Uso: python voetius2-fijos.py <trabajo>
import glob, re, sys, os
T = sys.argv[1]
FIJOS = [
    ('extraGermaniam', 'extra Germaniam'), ('nostraDesper.', 'nostra Desper.'), ('ludiMagistros', 'ludimagistros'),
    ('citatisHistoricis', 'citatis Historicis'), ('præleCtionibus', 'prælectionibus'), ('postTridentini', 'post-Tridentini'),
    ('suiHermanni', 'sui Hermanni'), ('autMonarchiæEcclesiasticæ(quâ', 'aut Monarchiæ Ecclesiasticæ (quâ'),
    ('aliumMagistratibus', 'alium Magistratibus'), ('decretaConciliorum,decretales', 'decreta Conciliorum, decretales'),
    ('tumMahumedistarum', 'tum Mahumedistarum'), ('Erasmoexemplum', 'Erasmo exemplum'),
    ('V Veemsius', 'Weemsius'), ('W addingo', 'Waddingo'), ('honorescil.', 'honore scil.'), ('V[ilegible]vii', 'Vesuvii'),
    ('Resp. Aeg.', 'Resp. Neg.'), ('suppositititium', 'supposititium'), ('delirla', 'deliria'), ('credetes', 'credentes'),
    ('prædití', 'præditi'), ('cAnt. Zadeel', 'Ant. Zadeel'), ('cAff.', 'Aff.'), ('[ilegible]Aff.', 'Aff.'),
    ('Zuvarezius', 'Suarezius'), ('Zwarezium', 'Suarezium'), ('Zuvarez', 'Suarez'), ('Zwarez', 'Suarez'),
]
RE = [(r'\bVV(?=[a-z])', 'W'), (r'Resp\.(Neg|Aff)\.(?=\S)', r'Resp. \1. '), (r'Resp\.(Neg|Aff)\.', r'Resp. \1.')]
n = 0
for f in sorted(glob.glob(os.path.join(T, 'texto', 'p*.txt'))):
    t0 = t = open(f, encoding='utf-8').read()
    for a, b in FIJOS: t = t.replace(a, b)
    for a, b in RE: t = re.sub(a, b, t)
    if t != t0: n += 1; open(f, 'w', encoding='utf-8').write(t)
print('páginas cambiadas:', n)
