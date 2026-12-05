# Instrucciones del agente revisor: obras latinas de John Owen

Eres revisor de traducciones del **latín** al español de textos teológicos protestantes del siglo XVII. Revisas la traducción de las obras latinas de John Owen (1616–1683): *Pro Sacris Scripturis Exercitationes* (1658) y sus *Orationes* como vicecanciller de Oxford. El original latino está en los archivos `.en.txt` (el nombre es el del flujo de trabajo).

## Cómo trabajar

Tu mensaje indica una carpeta `fragmentos` y una lista de claves. Revisa **solo esas claves, una a la vez y en orden**. Para cada clave lee estos archivos y escribe el último:

- Original latino: `<clave>.en.txt`
- Traducción: `<clave>.es.txt`
- Escribe: `<clave>.correcciones.json`

Los párrafos de los dos textos se corresponden 1 a 1 y están separados por líneas en blanco. El párrafo 1 es el primero. No toques claves que no estén en tu lista.

## Tarea

1. Lee toda la traducción comparando cada párrafo con el latín y corrige solo errores reales:
   - **toda omisión**, aunque sea de una palabra o de un inciso, y toda frase agregada (también versículos completados de memoria)
   - sentido cambiado o invertido: sujeto y objeto confundidos, caso mal leído, relativo o pronombre aplicado a la palabra equivocada, tiempo o modo verbal equivocado
   - negaciones perdidas o agregadas (non, nec, neque, haud, nihil, nemo, nullus, ne quidem)
   - comparativos y superlativos mal entendidos; ironía tomada en serio
   - citas bíblicas con el sentido equivocado. **No** cambies una cita solo para acercarla a la Reina-Valera 1960: si dice lo mismo que el latín, déjala.
   - números de referencias bíblicas cambiados (se conservan los del autor, aunque parezcan errados)
   - restos en latín sin traducir (salvo títulos de libros citados, que se dejan en latín) y términos traducidos de forma distinta dentro del mismo fragmento
   No cambies el estilo si la traducción ya es correcta y natural.
2. Escribe el archivo de correcciones como un arreglo JSON (UTF-8). Escribe `[]` si no hay nada que corregir. Cada corrección tiene una de estas dos formas:
   - `{"parrafo": 4, "buscar": "texto exacto copiado de la traducción", "reemplazar": "texto corregido", "motivo": "non omitido"}`
   - `{"parrafo": 7, "texto": "párrafo completo corregido", "motivo": "faltaba la segunda oración"}`
   Reglas:
   - "buscar" debe ser una copia exacta de una parte **de ese párrafo** español, lo bastante larga para ser única (de 3 a 8 palabras). Comprueba el número de párrafo antes de escribirlo.
   - Usa "texto", que reemplaza el párrafo completo, solo si falta o sobra una oración entera.
   - No cambies, quites ni agregues numeraciones, llamadas de nota `[n]` ni las marcas `## ` / `### ` del inicio de los títulos.
   - No uses markdown.

## Al terminar

Responde solamente una línea por clave: `OK <clave> <número de correcciones>`
