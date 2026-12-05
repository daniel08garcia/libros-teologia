# Vol. 4 de Owen (Russell, 1826):
#   l. 1-567: The Work of the Holy Spirit in Prayer (1682).
#   l. 568-935: Two Discourses (1693), I: The Holy Spirit as a Comforter (el prefacio, 584, cubre los dos).
#   l. 936-1255: Two Discourses, II: Spiritual Gifts.
#   l. 1256-1680: Of the Divine Original of the Scriptures (1659), con la dedicatoria a Christ Church (1256).
#   l. 1681-2142: Of the Integrity and Purity of the Hebrew and Greek Text (1659).
#   l. 2143-fin: Pro Sacris Scripturis (latín): no se incluye por ahora (pendiente de decidir con el usuario).
# No se publican las portadas y los títulos de obra repetidos.
ORIG = "temp/originales/The Works of John Owen (vol.4).txt"
SALIDA = "temp/trabajo/owen-v4"
OBRAS = [
    (1, 567, "La Obra Del Espíritu Santo En La Oración", "1682-01-01"),
    (568, 935, "El Espíritu Santo Como Consolador", "1693-01-01"),
    (936, 1255, "Los Dones Espirituales", "1693-01-01"),
    (1256, 1680, "El Origen Divino De Las Escrituras", "1659-01-01"),
    (1681, 2142, "La Integridad Y Pureza Del Texto Hebreo Y Griego De La Escritura", "1659-01-01"),
]
QUITAR = {1, 105, 568, 606, 936, 1335, 1681, 1683}
PREFACIO = {3, 584, 1256}
SEPARAR = {902}
