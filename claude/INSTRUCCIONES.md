# Instrucciones permanentes para trabajar el Atlas

Este repositorio es el Atlas del Foro de Inversiones de Córdoba (2018-2026). Es un sitio estático: HTML, JSON y CSV. No hay backend.

Leé también `README.md` y `BRIEF-para-revisar.md` antes de cambiar una cifra.

## Mapa

- `site/`: capítulos HTML, `nav.js`, JSON y CSV que lee cada capítulo.
- `datos/`: insumos. Listas del foro por edición, universo, Monitor, avisos, capital, actores, coinvertidas, estudio.
- `scripts/`: pipeline y validaciones. Rutas relativas a la raíz del repo.
- `aportes/`: bandeja para correcciones y altas. No pisa `datos/` ni `site/` hasta que alguien las incorpore.
- `claude/skills/`: skills para revisar una cifra, sumar un dato o proponer un capítulo.

## Capítulos

1. `index.html` Atlas
2. `impacto.html` Otras líneas
3. `coinvertidas.html` Cartera
4. `ranking.html` Ranking
5. `provincia.html` Provincia
6. `empleo.html` Empleo
7. `flujos.html` Flujos
8. `empresas.html` Empresas
9. `encordoba.html` En Córdoba
10. `seriea.html` Serie A
11. `cluster.html` Cluster tech
12. `fundadores.html` Fundadores
13. `plata.html` Quién pone la plata
14. `semillero.html` Semillero
15. `puerta.html` Puerta de entrada
16. `fichas.html` Fichas

Para ver el sitio: `cd site && python3 -m http.server 8000`.

## Reglas de método

- Cero datos inventados. Cada cifra lleva fuente y n.
- Escalera de evidencia: verificado / declarado / estimado. La confianza va por fila.
- Sin índice único.
- Sin atribución causal fuerte. El cruce del foro con rondas o empleo no prueba causa.
- Proyecciones rotuladas, con supuestos.
- Escritura sobria en español rioplatense neutro. Sin negación paralela, sin preguntas retóricas, sin frases remate, sin guiones largos.
- Listar, no cerrar conclusiones.
- Si algo no se sostiene con fuente, marcarlo como «sin evidencia pública» o dejarlo como pendiente.

## Privacidad

El repo es público. No agregues correos, teléfonos ni datos de contacto personales. Si un aporte trae un correo o un teléfono, rechazalo.

Los CSV de `datos/foro-ediciones/` ya no tienen columna de email. No la vuelvas a crear.

Para comprobar: `python3 scripts/verificar_privacidad.py`. Tiene que dar 0 correos y 0 teléfonos.

## Qué se puede tocar

- Textos de un capítulo, si la cifra sigue atada a su JSON y a su fuente.
- Filas de JSON o CSV cuando hay fuente y nivel de evidencia.
- `aportes/` para dejar hallazgos sin publicar todavía.
- Un capítulo nuevo, con el mismo estilo visual, su JSON y su entrada en `nav.js`.

## Qué no se toca sin pedido explícito

- Reescribir el historial de git.
- Publicar en Vercel u otro host.
- Inventar montos, inversores, trayectorias o logos.
- Completar un hueco con una estimación no rotulada.
- Volver a poner correos o teléfonos.

## Dónde dejar aportes

Usá las plantillas de `aportes/`:

- `correcciones.csv`
- `nuevos-fundadores.csv`
- `nuevas-rondas.csv`
- `nuevos-actores.csv`
- `consultas-y-hallazgos.md`

Después corré `python3 scripts/validar_aportes.py`.

## Flujo corto

1. Leer el capítulo y su JSON.
2. Contrastar la cifra con `datos/` o con la fuente citada.
3. Si hay que cambiar algo, dejar la fila en `aportes/` o editar el JSON y el HTML juntos.
4. Recalcular conteos afectados y anotar el antes y el después.
5. Verificar privacidad y abrir el capítulo en el servidor local.
