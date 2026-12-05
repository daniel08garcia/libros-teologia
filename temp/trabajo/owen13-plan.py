# Vol. 13 de Owen (Russell, 1826):
#   l. 1-1000: Indwelling Sin in Believers (1667): prefacio (l. 5); caps. I-XVII (l. 9 es el título repetido).
#   l. 1001-fin: The Grace and Duty of Being Spiritually Minded (1681): prefacio (l. 1005); caps. I-XXI
#       (l. 1021 es el título repetido; l. 1711 es el rótulo "PART II", sin texto).
ORIG = "temp/originales/The Works of John Owen (vol.13).txt"
SALIDA = "temp/trabajo/owen-v13"
OBRAS = [
    (1, 1000, "El Pecado Que Mora En Los Creyentes", "1667-01-01"),
    (1001, 10 ** 9, "La Gracia Y El Deber De Tener Una Mente Espiritual", "1681-01-01"),
]
QUITAR = {1, 9, 1001, 1021, 1711}
PREFACIO = {5, 1005}
