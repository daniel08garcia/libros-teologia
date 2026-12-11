# Números romanos de enumeración leídos como cifras («11.» = II., «111.» = III., «1v.» = IV.). Solo se cambian
# al comienzo de renglón, tras un fin de frase (palabra en minúscula que no es abreviatura de cita) o antes de
# Probl./Concl./Consect./Rat./Qu./Resp./Argum. Uso: python voetius2-romanos.py <trabajo> [--aplicar]
import glob, re, sys, os
T = sys.argv[1]; AP = '--aplicar' in sys.argv
ROM = {'11': 'II', '111': 'III', '1v': 'IV', '1V': 'IV', '1111': 'IIII', 'v1': 'VI', 'v11': 'VII', 'v111': 'VIII', '1x': 'IX'}
ABREV = set('quæst verf vers thesi disp pagin cap lib pag comment edit tract sect artic art can epist homil serm tom fol col part num qu arg cit loc dist distinct cent tit fl n p c v a dial orat'.split())
SIG = r'(?:Probl|Concl|Consect|Rat|Qu|Resp|Argum|Distinctiones|Objecti?)\b'
pat = re.compile(r'(^|(?<=\n)|(?:(?<![A-Za-zÀ-ÿæœ])(?P<prev>[a-zæœ][a-zæœ]*)\.|[;:]) )(?P<n>11|111|1v|1V|v11|v111)\.(?= (?P<sig>' + SIG + r')?[A-Z])')
n = 0
for f in sorted(glob.glob(os.path.join(T, 'texto', 'p*.txt'))):
    t = open(f, encoding='utf-8').read()
    def rep(m):
        global n
        prev = m.group('prev')
        if prev is not None and prev in ABREV and not m.group('sig'):
            return m.group(0)
        if prev is not None and len(prev) < 3 and not m.group('sig'):
            return m.group(0)
        n += 1
        print(f[-9:-4], (t[max(0, m.start() - 25):m.end() + 15]).replace('\n', ' '))
        return m.group(0)[:m.start('n') - m.start()] + ROM[m.group('n')] + '.'
    t2 = pat.sub(rep, t)
    if AP and t2 != t: open(f, 'w', encoding='utf-8').write(t2)
print('cambios:', n)
