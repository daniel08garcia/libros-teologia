ORIG = "temp/originales/[JO] The Works of John Owen (vol.21).txt"
SALIDA = "temp/trabajo/owen-v21"
# Doce escritos en inglés (las Orationes latinas, l. 2333-fin, ya están publicadas como «Discursos Académicos»).
# Fechas: año de publicación; los póstumos (censuras, dos cuestiones, divorcio, bautismo) llevan 1683.
OBRAS = [
    (1, 358, "Discurso Sobre El Amor Evangélico, La Paz Y La Unidad De La Iglesia", "1672-01-01"),
    (359, 944, "La Verdad Y La Inocencia Vindicadas", "1669-01-01"),
    (945, 1110, "La Indulgencia Y La Tolerancia Consideradas", "1667-01-01"),
    (1111, 1306, "Una Ofrenda De Paz", "1667-06-01"),
    (1307, 1472, "Una Palabra De Consejo A Los Ciudadanos De Londres", "1680-01-01"),
    (1473, 1502, "Examen De Las Aflicciones Presentes De Los No Conformistas", "1681-01-01"),
    (1503, 1564, "Carta Sobre Las Excomuniones Presentes", "1683-01-01"),
    (1565, 1766, "Discurso Sobre La Administración De Las Censuras De La Iglesia", "1683-02-01"),
    (1767, 2001, "Respuesta A Dos Cuestiones Y Doce Argumentos Contra La Conformidad", "1683-03-01"),
    (2002, 2057, "Del Nuevo Matrimonio Después Del Divorcio Por Adulterio", "1683-04-01"),
    (2058, 2268, "Del Bautismo De Infantes Y De La Inmersión", "1683-05-01"),
    (2269, 2332, "Reflexiones Sobre Un Libelo Difamatorio", "1670-01-01"),
]
# Título de portada + epígrafe + título repetido + primer texto van en una sola pieza.
JUNTAR = {5, 7, 363, 947, 1117, 1309, 1475, 1505, 1567, 1771, 1773, 1777, 1825, 1863, 2004, 2060, 2062, 2179, 2271}
# El examen del cap. 4 es muy breve: va con el del cap. 5.
JUNTAR |= {771}
