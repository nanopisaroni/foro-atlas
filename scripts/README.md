# Scripts

Los que quedaron guardados. Todos tienen rutas absolutas de la máquina de Hermes: hay que ajustarlas.

- `clean_universe2.py`: lee las listas del foro por edición y arma `universe_groups.json`. Es el paso que dejó el universo en 2.103: descarta marcadores («ninguna», «nadie», «startup»), fusiona sufijos societarios y variantes con `difflib` a umbral 0,94. Escribe en `/tmp/universe_groups.json`.
- `build_empresas2.py`: toma `universe_groups.json`, `directorio26.json`, `coinvertidas.json` y `actores.json`; clasifica cada empresa por tipo (dominio del correo primero, después Monitor y Agencia, actor del tracker, nombre como desempate) y escribe `empresas.json` y `empresas.csv`.
- `export_jobs.py`: toma los avisos de LinkedIn (`linkedin_cordoba.json` y `linkedin_cordoba2.json`), deduplica por empresa y puesto, les asigna categoría con listas curadas y escribe `avisos-tech-cordoba.csv`.
- `xlsx_seriea.py`: convierte `seriea.json` en planilla XLSX.

Falta en este paquete el código de los capítulos que se armaron en celdas de la sesión: impacto, ranking, provincia, empleo, flujos, encordoba, cluster y fundadores. Sus resultados están en `site/` y sus insumos en `datos/`.
