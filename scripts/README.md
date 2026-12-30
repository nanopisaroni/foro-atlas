# Scripts

Rutas relativas a la raíz del repo.

- `clean_universe2.py`: lee `datos/foro-ediciones/` y arma `datos/universe_groups.json`. Descarta marcadores, fusiona sufijos y variantes con umbral 0,94. Las listas publicadas ya no tienen correos; si hace falta, reusa los dominios del universo previo.
- `build_empresas2.py`: toma `datos/universe_groups.json`, `datos/directorio26.json`, `datos/coinvertidas.json` y `datos/actores.json`; clasifica cada empresa y escribe `site/empresas.json`.
- `export_jobs.py`: toma `datos/linkedin_cordoba.json` y `datos/linkedin_cordoba2.json`, deduplica y escribe `datos/avisos-tech-cordoba.csv`.
- `xlsx_seriea.py`: convierte `site/seriea.json` en `datos/startups-serie-a-cordoba.xlsx`.
- `aplicar_privacidad.py`: quita la columna de correos y reemplaza correos y teléfonos personales.
- `verificar_privacidad.py`: exige 0 correos y 0 teléfonos en `datos/` y `site/`.
- `unificar_addventure.py`: fusiona las variantes de ADDventure. Ya se aplicó en este corte.
- `generar_capitulos.py`: arma `site/plata.json`, `site/semillero.json` y `site/puerta.json`.
- `validar_aportes.py`: valida las plantillas de `aportes/`.

Falta el código de algunos capítulos que se armaron en celdas de la sesión original. Sus resultados están en `site/` y sus insumos en `datos/`.
