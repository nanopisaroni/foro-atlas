---
name: proponer-capitulo-atlas
description: Armar un capítulo nuevo del Atlas respetando el estilo visual, las reglas de método y la navegación.
---

# Proponer un capítulo del Atlas

Usá esta skill cuando pidan un capítulo nuevo.

## Entregables

1. `site/<slug>.html` con el mismo sistema visual: papel `#f2eee4`, tinta `#14120f`, acento `#b23a12`, Fraunces, IBM Plex Mono, Inter.
2. `site/<slug>.json` con las cifras, n, fuentes y nivel de evidencia por fila.
3. Entrada en `site/nav.js`.
4. Mención en `README.md`.

## Estructura mínima del HTML

- Encabezado con número de placa.
- Título y bajada.
- Placas con cifras y n.
- Tablas o listas alimentadas por el JSON.
- Notas de método y límites.
- Pie con fuentes.
- `fetch` del JSON y `<script src="/nav.js">`.

## Reglas

- Cada cifra con fuente y n.
- Sin logos inventados. Texto.
- Sin conclusiones de causa.
- Proyecciones rotuladas.
- Español rioplatense neutro. Sin negación paralela, sin preguntas retóricas, sin frases remate, sin guiones largos.
- Privacidad: solo nombres y datos públicos.

## Verificación

1. `cd site && python3 -m http.server 8000`
2. Abrir el capítulo y los vecinos de `nav.js`.
3. Consola sin errores.
4. `python3 scripts/verificar_privacidad.py`
