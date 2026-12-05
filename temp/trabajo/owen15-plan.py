import re

ORIG = "temp/originales/The Works of John Owen (vol.15).txt"
SALIDA = "temp/trabajo/owen-v15"
# Sermones (cada uno publicado aparte, con su dedicatoria como id 0).
OBRAS = [
    (1, 598, "Una Visión De Misericordia Libre E Inmutable", "1646-04-29"),
    (599, 1206, "Ebenezer, Memorial De La Liberación De Essex", "1648-09-28"),
    (1207, 2023, "El Celo Justo Alentado Por La Protección Divina", "1649-01-31"),
    (2024, 2340, "La Firmeza De Las Promesas Y El Pecado De Vacilar", "1650-02-28"),
    (2341, 2628, "La Fuerza De La Fe", "1650-03-01"),
    (2629, 3098, "La Conmoción Y Traslación Del Cielo Y De La Tierra", "1649-04-19"),
    (3099, 3355, "El Renuevo Del Señor, Hermosura De Sion", "1650-12-01"),
    (3356, 3656, "La Ventaja Del Reino De Cristo En La Conmoción De Los Reinos", "1651-10-24"),
    (3657, 3887, "El Descanso Del Santo Que Trabaja", "1652-02-06"),
    (3888, 4128, "El Reino De Cristo Y El Poder Del Magistrado", "1652-10-13"),
    (4129, 4349, "La Obra De Dios Al Fundar Sion", "1656-09-17"),
    (4350, 10 ** 9, "La Presencia De Dios Con Su Pueblo", "1656-10-30"),
]


def sin_llamada(n):
    return lambda l: l.replace(f"[{n}]", "", 1)


def nota_a_texto(n):
    return lambda l: l[len(f"[{n}] "):]


REEMPLAZAR = [
    # Dedicatoria latina: todo el texto está en el título; se le da un título y queda como párrafo.
    (1, "## AMPLISSIMO", lambda l: "## DEDICATIO.\n\n" + l[3:]),
    # Sermón I y XI: la nota de la fecha se queda; la llamada pasa del título al texto.
    (3, "## SERMON I.[1]", sin_llamada(1)),
    (9, "And a vision appeared", lambda l: l + "[1]"),
    (3888, "## SERMON XI.[320]", sin_llamada(320)),
    (3890, "I Daniel was grieved", lambda l: l + "[320]"),
    # Notas de fecha de los demás sermones: pasan a ser un párrafo de la dedicatoria.
    (599, "## SERMON II.", sin_llamada(149)),
    (604, "[149] N. B.", lambda l: ""),
    (1207, "## SERMON III.[201]", sin_llamada(201)),
    (1210, "[201] ", nota_a_texto(201)),
    (2024, "## SERMON IV.[228]", sin_llamada(228)),
    (2027, "[228] ", nota_a_texto(228)),
    (2629, "## SERMON VII.[231]", sin_llamada(231)),
    (2632, "[231] ", nota_a_texto(231)),
    (3099, "## SERMON VIII.[291]", sin_llamada(291)),
    (3102, "[291] These two", lambda l: ""),
    (3356, "## SERMON IX.[292]", sin_llamada(292)),
    (3359, "[292] ", nota_a_texto(292)),
    (3657, "## SERMON X.[319]", sin_llamada(319)),
    (3660, "[319] ", nota_a_texto(319)),
    (4129, "## SERMON XII.[325]", sin_llamada(325)),
    (4132, "[325] ", nota_a_texto(325)),
    (4350, "## SERMON XIII.[326]", sin_llamada(326)),
    (4353, "[326] ", nota_a_texto(326)),
]
# Título y dedicatorias de cada sermón: id 0 (las que van seguidas se juntan).
PREFACIO = {1, 599, 606, 643, 1207, 1212, 2024, 2029, 2629, 2634, 3099, 3104, 3356, 3361, 3657, 3662, 4129, 4134,
            4350, 4355}
# El ensayo rural: «Al lector» y el ensayo van juntos.
JUNTAR = {423}
