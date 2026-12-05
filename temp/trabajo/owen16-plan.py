import io, re

ORIG = "temp/originales/[JO] The Works of John Owen (vol.16).txt"
SALIDA = "temp/trabajo/owen-v16"
# Un sermón (o serie de sermones sobre el mismo texto) por carpeta. Fechas: las de las notas de Russell;
# las que no tienen fecha llevan un año aproximado (el índice solo usa el año).
OBRAS = [
    (1, 137, "La Gloria E Interés De Las Naciones Que Profesan El Evangelio", "1659-01-01"),
    (138, 270, "Cómo Disponer El Corazón Para Soportar Las Reprensiones", "1674-01-01"),
    (271, 515, "La Cámara De Imágenes De La Iglesia De Roma Puesta Al Descubierto", "1682-01-01"),
    (516, 676, "Palabras Oportunas Para Los Protestantes Ingleses", "1681-12-22"),
    (677, 840, "La Naturaleza Y Hermosura Del Culto Evangélico", "1670-01-01"),
    (841, 1302, "Andar Humildemente Con Dios", "1670-01-01"),
    (1303, 1676, "Los Cambios Providenciales, Argumento Para La Santidad Universal", "1659-01-01"),
    (1677, 1843, "El Poder Humano Derrotado", "1649-06-07"),
    (1844, 2041, "El Pecado Y El Juicio De La Esterilidad Espiritual", "1670-01-01"),
    (2042, 2180, "Dios Retira Su Presencia Para Corregir A Su Iglesia", "1675-03-21"),
    (2181, 2317, "Tiempos Peligrosos", "1676-11-03"),
    (2318, 2376, "El Mal Y El Peligro De Los Escándalos", "1681-09-30"),
    (2377, 2509, "El Cuidado Pastoral De Cristo", "1673-10-16"),
    (2510, 2610, "La Hermosura Y La Fortaleza De Sion", "1675-04-22"),
    (2611, 2788, "El Poder Divino Del Evangelio", "1670-05-19"),
    (2789, 2970, "Dios, La Roca De Los Santos", "1670-11-11"),
    (2971, 3069, "El Cristiano, Templo De Dios", "1674-03-27"),
    (3070, 3174, "La Caridad Evangélica", "1673-06-05"),
    (3175, 3327, "La Obra Cristiana De Morir Cada Día", "1680-09-26"),
    (3328, 10 ** 9, "Casos Prácticos De Conciencia Resueltos", "1672-01-28"),
]


def sin_llamada(n):
    return lambda l: l.replace(f"[{n}]", "", 1)


def nota_a_texto(n):
    return lambda l: l[len(f"[{n}] "):]


def con_llamada(n):
    return lambda l: l + f"[{n}]"


_L = io.open(ORIG, encoding="utf-8").read().split("\n")
REEMPLAZAR = [
    # Sermón XIV y XVII: la nota de la fecha pasa a ser un párrafo de la dedicatoria / el prefacio.
    (1, "## SERMON XIV.[1]", sin_llamada(1)), (4, "[1] ", nota_a_texto(1)),
    (516, "## SERMON XVII.[4]", sin_llamada(4)), (519, "[4] ", nota_a_texto(4)),
]
# Demás títulos con llamada de nota: la llamada pasa a la primera línea del texto.
for _i, _l in enumerate(_L, 1):
    _m = re.match(r"## (SERMON|DISCOURSE) [IVXL]+\.\[(\d+)\]", _l)
    if _m and _i not in (1, 516):
        _n = int(_m.group(2))
        _j = _i + 1
        while not _L[_j - 1].strip():
            _j += 1
        REEMPLAZAR.append((_i, _l[:12], sin_llamada(_n)))
        REEMPLAZAR.append((_j, _L[_j - 1][:12], con_llamada(_n)))
PREFACIO = {1, 6, 516, 521}
QUITAR = {3328}
