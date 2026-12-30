---
name: sumar-dato-atlas
description: Agregar una ronda, fundador, actor o corrección al Atlas usando las plantillas de aportes, con fuente y nivel de evidencia.
---

# Sumar un dato al Atlas

Usá esta skill cuando haya una ronda, un fundador, un actor o una corrección para incorporar.

## Dónde dejarlo

No pises `datos/` ni `site/` en el primer paso. Completá la plantilla que corresponda en `aportes/`:

- corrección: `aportes/correcciones.csv`
- fundador: `aportes/nuevos-fundadores.csv`
- ronda: `aportes/nuevas-rondas.csv`
- actor: `aportes/nuevos-actores.csv`

## Campos obligatorios

- `fuente_url` no puede quedar vacía.
- `nivel_evidencia` tiene que ser `verificado`, `declarado` o `estimado`.
- `fecha` y `autor`.
- Nada de correos ni teléfonos.

## Después

1. Corré `python3 scripts/validar_aportes.py`.
2. Si la validación pasa, proponé el cambio en el JSON o CSV de destino.
3. Actualizá el HTML si el titular o la tabla muestran ese dato.
4. Recalculá n y anotá antes → después.
5. Corré `python3 scripts/verificar_privacidad.py`.

## Límites

- Sin fuente, no se suma.
- Un rol de «director» no entra como fundador, CEO o CTO.
- Una declaración compuesta de dos organizaciones no se fusiona a ciegas: documentá la regla.
