# Hace tiras con los encabezados de las páginas de un PDF escaneado (40 por imagen) para leer
# los números impresos y detectar páginas que faltan o están duplicadas.
# Uso: python temp/trabajo/voetius-encabezados.py <pdf> <primera> <última> <carpeta-salida>
# Luego: un agente lee cada imagen y escribe «página<TAB>número<TAB>L/R» en leidos-*.txt,
# y voetius-desfase.py muestra dónde cambia la diferencia entre página del PDF e impresa.
import fitz, sys, os
pdf, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
os.makedirs(out, exist_ok=True)
d = fitz.open(pdf)
W, H = d[0].rect.width, d[0].rect.height
paginas = list(range(a, b + 1))
for n, i in enumerate(range(0, len(paginas), 40), 1):
    grupo = paginas[i:i + 40]
    h = H * 0.05
    o = fitz.open(); pg = o.new_page(width=W + 60, height=h * len(grupo))
    for j, p in enumerate(grupo):
        r = d[p - 1].rect
        pg.show_pdf_page(fitz.Rect(60, j * h, W + 60, (j + 1) * h), d, p - 1,
                         clip=fitz.Rect(0, r.height * 0.025, r.width, r.height * 0.075))
        pg.insert_text((2, j * h + h * 0.6), str(p), fontsize=14, color=(1, 0, 0))
    pg.get_pixmap(dpi=75).save(os.path.join(out, 'e%02d.png' % n))
print(n, 'imágenes en', out)
