ORIG = "temp/originales/[JO] The Works of John Owen (vol.18).txt"
SALIDA = "temp/trabajo/owen-v18"
# Tres obras contra el papismo. Fechas: año de publicación (Fiat Lux 1662, Vindicación 1664; Roma: imprimatur).
OBRAS = [
    (1, 504, "Animadversiones Sobre Fiat Lux", "1662-01-01"),
    (505, 1474, "Vindicación De Las Animadversiones Sobre Fiat Lux", "1664-01-01"),
    (1475, 10 ** 9, "La Iglesia De Roma No Es Guía Segura", "1679-03-05"),
]
PREFACIO = {1, 3, 13, 505, 507, 1475, 1481}
# Título de la obra repetido antes del cap. I.
QUITAR = {31, 517}
