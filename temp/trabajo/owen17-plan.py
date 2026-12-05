import io, re

ORIG = "temp/originales/[JO] The Works of John Owen (vol.17).txt"
SALIDA = "temp/trabajo/owen-v17"
# Trece sermones (un sermón o serie sobre el mismo texto por carpeta), los 25 discursos de la Cena,
# la Apostasía y dos tratados breves. Fechas: las de las notas de Russell; las obras sin fecha llevan el año
# de publicación (el índice solo usa el año).
OBRAS = [
    (1, 214, "El Pacto Eterno, Sostén Del Creyente En La Aflicción", "1669-06-27"),
    (215, 295, "El Ministerio, Don De Cristo Exaltado", "1673-01-23"),
    (296, 352, "Los Dones Del Espíritu En El Ministerio", "1678-04-03"),
    (353, 436, "Pastores Según El Corazón De Dios", "1682-09-08"),
    (437, 768, "El Cantar De Amores, Exposición Del Salmo XLV", "1674-06-07"),
    (769, 988, "El Justo Vivirá Por Su Fe", "1680-04-09"),
    (989, 2069, "Discursos Para La Cena Del Señor", "1669-10-10"),
    (2070, 3292, "La Naturaleza De La Apostasía", "1676-01-01"),
    (3293, 3352, "Consideraciones Sobre La Unión Entre Los Protestantes", "1680-01-01"),
    (3353, 10 ** 9, "El Estado Y El Destino De La Religión Protestante", "1682-01-01"),
]


def sin_llamada(n):
    return lambda l: l.replace(f"[{n}]", "", 1)


def con_llamada(n):
    return lambda l: l + f"[{n}]"


_L = io.open(ORIG, encoding="utf-8").read().split("\n")
REEMPLAZAR = []
# Títulos con llamada de nota (la fecha): la llamada pasa a la primera línea del texto.
for _i, _l in enumerate(_L, 1):
    _m = re.match(r"## (SERMON|DISCOURSE) [IVXL]+\.\[(\d+)\]", _l)
    if _m:
        _n = int(_m.group(2))
        _j = _i + 1
        while not _L[_j - 1].strip():
            _j += 1
        REEMPLAZAR.append((_i, _l[:12], sin_llamada(_n)))
        REEMPLAZAR.append((_j, _L[_j - 1][:12], con_llamada(_n)))
PREFACIO = {1, 5, 989, 993, 1011, 2070, 2074}
# Encabezados sin texto propio (el título de la obra repetido antes del cap. I o del texto).
QUITAR = {2104, 3293, 3353}
