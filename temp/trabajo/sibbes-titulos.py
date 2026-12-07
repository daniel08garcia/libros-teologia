"""Títulos ## / ### de un volumen de The Complete Works of Richard Sibbes (Nichol/Grosart).

uso: python sibbes-titulos.py temp/trabajo/ocr-sibbes-vN [--aplicar]

Sin --aplicar solo lista los cambios. Con --aplicar guarda antes una copia de texto/ en texto-antes-titulos/.

Reglas (el agente marcó con `## ` todo renglón aparte en mayúsculas o centrado):
1. Dos `## ` seguidos, cuando el primero no acaba en punto («TO THE RIGHT HONOURABLE» + «SIR MAURICE
   ABBOT KNIGHT,»), son un solo título.
2. Un título en mayúsculas que no es genérico (NOTE, NOTES, TO THE…, SERMON, VERSE, CHAPTER…) empieza una
   obra (`## `) si está solo en su página (portadilla), si es el primero desde las NOTES de la obra anterior
   o si lo sigue la `## NOTE.` del editor con la portada original (obras sin NOTES al final).
3. La repetición del título de la obra en curso (la portadilla, el título de la portada del editor y el del
   comienzo del texto) se borra.
4. La repetición inmediata de un subtítulo en mayúsculas (SALVATION APPLIED en la portada del editor y al
   comienzo del sermón) también se borra.
5. Todo lo demás (NOTE, NOTES, dedicatorias, TO THE READER, SERMON, VERSE, CHAPTER, títulos en minúscula)
   baja a `### `.
"""
import os, re, shutil, sys

GENERICOS = re.compile(
    r"^(\[?CHAP|PREFATORY|NOTES?\b|TO THE|TO MY|TO ALL|DIRECTIONS|THE EPISTLE|EPISTLE|VERSE|SERMON|"
    r"THE (FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH|ELEVENTH|TWELFTH|LAST) SERMON|"
    r"THE PREFACE|PREFACE|A PREFACE|THE CONTENTS|CONTENTS|THE PRAYER|A PRAYER|POSTSCRIPT|THE CONCLUSION|"
    r"CONCLUSION|THE APPLICATION|USE|DOCTRINE|THE TEXT|APPENDIX|INTRODUCTION|THE INTRODUCTION|MEMOIR)")


def letras(t):
    t = re.sub(r"\[\d+\]", "", t)
    return re.sub(r"[^A-Za-z]", "", t).upper()


def mayusculas(t):
    t = re.sub(r"\[\d+\]", "", t)
    l = re.sub(r"[^A-Za-z]", "", t)
    return bool(l) and l.upper() == l


def main():
    carpeta = sys.argv[1]
    aplicar = "--aplicar" in sys.argv
    texto = os.path.join(carpeta, "texto")
    paginas = sorted(f for f in os.listdir(texto) if re.match(r"p\d{4}\.txt$", f))
    obra = None          # letras del título de la obra en curso
    tras_notas = True    # aún no hay obra desde las últimas NOTES
    ultimo_sub = None    # último subtítulo en mayúsculas (para borrar su repetición)
    cambios = {}
    for f in paginas:
        ruta = os.path.join(texto, f)
        lineas = open(ruta, encoding="utf-8").read().split("\n")
        cuerpo_fin = lineas.index("---NOTAS---") if "---NOTAS---" in lineas else len(lineas)
        cuerpo = [l for l in lineas[:cuerpo_fin] if l.strip() and l.strip() != "[[sigue]]"]
        portadilla = len(cuerpo) == 1 and cuerpo[0].startswith("## ")
        nuevas = []
        i = 0
        cambiado = False
        while i < len(lineas):
            l = lineas[i]
            if i >= cuerpo_fin or not l.startswith("## "):
                nuevas.append(l)
                i += 1
                continue
            # regla 1: juntar títulos partidos
            titulo = l[3:].strip()
            j = i + 1
            while not re.sub(r"(\[\d+\])+$", "", titulo).rstrip().endswith(".") and j < cuerpo_fin:
                k = j
                while k < cuerpo_fin and not lineas[k].strip():
                    k += 1
                if k < cuerpo_fin and lineas[k].startswith("## "):
                    titulo = titulo + " " + lineas[k][3:].strip()
                    j = k + 1
                else:
                    break
            if j > i + 1:
                cambiado = True
            if mayusculas(titulo) and not GENERICOS.match(re.sub(r"^[\['‘]+", "", titulo)):
                if letras(titulo) == obra:
                    print("%s  borra  %s" % (f, titulo))
                    cambiado = True
                    # quita también la línea en blanco que sigue
                    if j < len(lineas) and not lineas[j].strip() and nuevas and not nuevas[-1].strip():
                        j += 1
                    i = j
                    continue
                # el título de obra suele ir seguido de la NOTE del editor con la portada original
                k = j
                while k < cuerpo_fin and not lineas[k].strip():
                    k += 1
                seguido_de_note = k < cuerpo_fin and re.match(r"^## NOTE\.?$", lineas[k].strip())
                if portadilla or tras_notas or obra is None or seguido_de_note:
                    obra = letras(titulo)
                    ultimo_sub = None
                    tras_notas = False
                    nuevas.append("## " + titulo)
                    print("%s  ##     %s" % (f, titulo))
                    i = j
                    continue
            nivel = "### "
            if mayusculas(titulo) and letras(titulo) == ultimo_sub and not GENERICOS.match(re.sub(r"^[\['‘]+", "", titulo)):
                print("%s  borra  %s" % (f, titulo))
                cambiado = True
                if j < len(lineas) and not lineas[j].strip() and nuevas and not nuevas[-1].strip():
                    j += 1
                i = j
                continue
            ultimo_sub = letras(titulo) if mayusculas(titulo) else ultimo_sub
            if re.match(r"^NOTES\.?$", re.sub(r"\[\d+\]", "", titulo)):
                tras_notas = True
            nuevas.append(nivel + titulo)
            cambiado = True
            print("%s  ###    %s" % (f, titulo))
            i = j
        if cambiado:
            cambios[ruta] = "\n".join(nuevas)
    print("\npáginas cambiadas: %d" % len(cambios))
    if aplicar:
        copia = os.path.join(carpeta, "texto-antes-titulos")
        if not os.path.exists(copia):
            shutil.copytree(texto, copia)
        for ruta, t in cambios.items():
            open(ruta, "w", encoding="utf-8").write(t)
        print("aplicado (copia en %s)" % copia)


main()
