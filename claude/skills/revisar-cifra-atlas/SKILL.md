---
name: revisar-cifra-atlas
description: Verificar una cifra de un capítulo del Atlas contra su JSON y su fuente, y reportar el resultado con n y nivel de evidencia.
---

# Revisar una cifra del Atlas

Usá esta skill cuando pidan chequear un número, un n o un titular de cualquier capítulo.

## Pasos

1. Identificá el capítulo (`site/*.html`) y el archivo de datos que lee (`site/*.json` o `site/*.csv`).
2. Anotá la cifra tal como aparece en el HTML.
3. Recalculá o leé el mismo valor en el JSON o CSV del capítulo.
4. Buscá la fuente en `datos/` o en el pie del capítulo.
5. Comprobá n, año y unidad.
6. Si la misma cifra aparece en otro capítulo, compará las dos.

## Qué reportar

- Cifra en el HTML
- Valor en el JSON o CSV
- Fuente
- n
- Nivel de evidencia: verificado / declarado / estimado
- Si cierra o no cierra
- Si no cierra: diferencia y archivos involucrados

## Límites

- No inventes el valor que falta.
- Si no hay fuente reproducible, escribí «sin evidencia pública» o «no sostenido».
- No atribuyas causa.
- No uses un índice único.
