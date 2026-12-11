# Limpieza de la Pars II de Voetius (ocr-voetius-d2): ſ, cirílicas, rayas de abreviatura, comillas „ de margen,
# reclamos que quedaron tras perkins-reclamos.py. Uso: python voetius2-limpieza.py <trabajo> [--aplicar]
import glob, re, sys, os
T = sys.argv[1]; AP = '--aplicar' in sys.argv
CYR = str.maketrans({'а': 'a', 'е': 'e', 'о': 'o', 'р': 'p', 'с': 'c', 'х': 'x', 'і': 'i', 'у': 'y'})
FIJOS = {
    'induētas': 'inductas', 'cū ': 'cum ', 'rediturōs': 'redituros', 'thesēos': 'theseos', 'alterā parte': 'alterâ parte',
    'communionē': 'communionem', 'vindiciās': 'vindicias', 'decertandū': 'decertandum', 'pseudoprophēticam': 'pseudopropheticam',
    'Alcoranī': 'Alcorani', 'strictūras': 'stricturas', 'Spiritī-': 'Spiriti-', 'Socinianī': 'Sociniani',
}
# comienzos de página que repiten el reclamo y la palabra cortada en la anterior
INICIOS = {253: ('& Clementi', 'menti'), 384: ('Æthiops', 'ops'), 561: ('à nobis', 'bis'), 609: ('& Schickardum', 'kardum'),
           682: ('& aliorum', 'orum'), 939: ('& prudenter', 'denter'), 1143: ('& styli', 'li'), 835: ('que abominanda', 'que abominanda')}
SEP = '---NOTAS---'
n = 0
for f in sorted(glob.glob(os.path.join(T, 'texto', 'p*.txt'))):
    p = int(f[-8:-4]); t0 = open(f, encoding='utf-8').read()
    cuerpo, sep, notas = t0.partition(SEP)
    t = cuerpo.replace('ſ', 's').translate(CYR)
    for a, b in FIJOS.items(): t = t.replace(a, b)
    if p in INICIOS:
        a, b = INICIOS[p]
        t = re.sub(r'^(\s*(?:\[\[sigue\]\]\n)?)' + re.escape(a), lambda m: m.group(1) + b, t, count=1)
    # comillas „ de margen: «co- „ natus» -> «conatus»; «de„mum» -> «demum»; si hay ” de cierre, se deja una cita «…»
    t = re.sub(r'(\w)-\s*„\s*(\w)', r'\1\2', t)
    t = re.sub(r'(\w)„(\w)', r'\1\2', t)
    t = re.sub(r'„([^„”\n]{1,600}?)”', r'«\1»', t)
    t = re.sub(r'[ \t]*„[ \t]*', ' ', t)
    t = re.sub(r'(?m)^ +| +$', '', t); t = re.sub(r'  +', ' ', t)
    t = t + sep + notas
    if t != t0:
        n += 1
        if AP: open(f, 'w', encoding='utf-8').write(t)
print('páginas cambiadas:', n, '' if AP else '(sin --aplicar)')
