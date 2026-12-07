# Libros de teología

Biblioteca de sermones y libros puritanos y reformados traducidos al español, publicados como HTML estático.

## Estructura

- `siglo/<siglo>/<Autor>/...html`: los textos publicados (por ejemplo `siglo/XVII/John Owen/`). Las obras de varios autores van en `siglo/<siglo>/Varios Autores/<Obra>/<Serie>/`.
- `index.html`: índice generado; no se edita a mano. Después de agregar o renombrar archivos, se regenera con `node createToC.js && npx --yes prettier@3.3.3 --write index.html`. El diseño está en `indice/` (`plantilla.html`, `indice.css`, `indice.js`) y los datos de autores (años de vida, color, colecciones), series y títulos de obra en `indice/autores.json`. Si `createToC.js` avisa de un autor sin datos, agrégalo ahí.
- Los siglos de `siglo/` son los de la época en que el autor escribió la obra, no los de la edición traducida.
- Búsqueda por palabras: `crearBusqueda.js` genera `pagefind/` (un registro por párrafo; no se versiona). Búsqueda por sentido: `crearVectores.js` guarda los vectores de cada texto en `vectores/` (sí se versiona; solo calcula los textos nuevos o modificados) y arma `semantica/` (no se versiona). `comun.js` tiene la regla de párrafos que comparten ambos y que `indice/indice.js` repite en el navegador. El sitio lo publica la GitHub Action `.github/workflows/publicar.yml`, que corre los tres scripts; `temp/` no se publica.
- `temp/originales/`: originales en inglés que el usuario deja para traducir.
- `temp/trabajo/`: carpetas de trabajo de cada traducción (ignoradas por git). Los archivos sueltos de la raíz, como las instrucciones de agentes y los scripts `cripplegate-*.js`, sí se versionan.
- `temp/ocr_agent.md`: guía para transcribir PDFs escaneados a `.txt` con agentes Haiku (`.claude/agents/ocr-transcriptor.md`) y el script `temp/scripts/ocr.py` (Python con PyMuPDF: info, preparar, pendientes, limpiar, validar, cortes, capa, unir). Al terminar cada libro, se agregan a esa guía (bitácora de la sección 6), al agente o al script las lecciones nuevas.
- `temp/scripts/sermones.js`: herramienta del flujo de traducción (dividir, revisar, aplicar, unir, html, validar). `temp/scripts/falsos-cognados.json` es el glosario que usa `revisar`.

## Transcribir un PDF escaneado

Cuando el usuario pida transcribir (u "OCR") un PDF, sigue la guía `temp/ocr_agent.md` sin esperar a que la mencione: flujo con `temp/scripts/ocr.py`, agentes `ocr-transcriptor` (Haiku, lotes de 5 páginas, como máximo 20 a la vez), validación, cortes, títulos y unión en un `.txt` en `temp/originales/`. Al terminar, agrega las lecciones a la guía (paso 10 y bitácora de la sección 6).

## Traducir un libro o sermón

Sigue la guía `temp/ai_agent.md`: flujo completo, parámetros, prompts de los agentes y glosario de falsos cognados. La sección 4.1 cubre los libros de varios autores y usa *Puritan Sermons: The Morning Exercises at Cripplegate* como ejemplo. Sus instrucciones de agentes (`temp/trabajo/cripplegate-traductor.md` y `cripplegate-revisor.md`) sirven de modelo para obras nuevas. La sección 4.5 cubre las obras completas en muchos volúmenes, con *The Works of John Owen* como ejemplo: un solo juego de scripts `owen-*` en `temp/trabajo/` y un `owenN-plan.py` por volumen.

- Usa agentes Haiku para traducir y revisar (el usuario lo prefiere por costo) y lanza como máximo 20 a la vez.
- Antes de `aplicar`, filtra las correcciones de citas bíblicas hechas de memoria (`temp/trabajo/cripplegate-filtrar-citas.js`).
- Termina siempre con `validar` (0 errores), regenerando el índice y ejecutando `node crearVectores.js` para los vectores de los textos nuevos.

## Reglas

- No hagas commits ni borres archivos sin confirmación del usuario. El usuario hace sus propios commits.
- `siglo/XVII/William Bates/El Pecado El Mal Más Formidable II.html` está vacío a propósito (es un recordatorio de traducción pendiente). No lo borres ni lo trates como un error.
- Responde al usuario en español.
