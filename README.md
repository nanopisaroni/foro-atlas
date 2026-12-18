# Atlas del Foro de Inversiones de Córdoba

Doce capítulos estáticos sobre el Foro de Inversiones de Córdoba (2018-2026): quién fue, con qué empresas, qué rondas hubo, qué pasó con el empleo y con el cluster tech. Sin backend ni base de datos: HTML, JSON y CSV que se sirven tal cual.

Sitio publicado: https://foro-atlas.vercel.app

## Mapa

- `site/`: los 12 capítulos, `nav.js` con la barra y los datos que cada uno lee (`*.json`, `*.csv`).
- `datos/`: los insumos originales. Listas del foro por edición (CSV), directorio de startups 2026 (XLSX), universo normalizado (`universe_groups.json`, `directorio26.json`), avisos tech de LinkedIn (`avisos-tech-cordoba.csv`), coinvertidas de la Agencia, `actores.json`, `capital.json`, `estudio.json`.
- `scripts/`: la parte del pipeline que quedó guardada como archivo. Ver `scripts/README.md`.

Capítulos, en orden:

1. `index.html` Atlas: el foro, la matriz y las rondas
2. `impacto.html` Otras líneas: empleo, ventas y socios
3. `coinvertidas.html` Cartera: las 89 coinvertidas de la Agencia
4. `ranking.html` Ranking: Córdoba en el mapa
5. `provincia.html` Provincia: política, industrias y comercio
6. `empleo.html` Empleo: el stock privado registrado
7. `flujos.html` Flujos: altas y bajas mes a mes
8. `empresas.html` Empresas: las 2.103 de las listas
9. `encordoba.html` En Córdoba: startups con ronda y rastro local
10. `seriea.html` Serie A: con equipo o búsquedas en Córdoba
11. `cluster.html` Cluster tech: oficinas y empleadores del sector
12. `fundadores.html` Fundadores: de qué escuelas salieron y por dónde pasaron

## Ver en local

Los capítulos cargan JSON con `fetch`. Con `file://` eso falla. Levantar un servidor:

```
cd site && python3 -m http.server 8000
```

Y abrir http://localhost:8000/index.html

## Reglas de método (no romperlas)

- Sin datos inventados. Cada cifra con fuente y con n.
- Escalera de evidencia: verificado / declarado / estimado. La confianza va por fila.
- Presencia en Córdoba: se publica con confianza por fila. Los titulares cuentan sólo confianza media o alta; lo dudoso va como indicio parcial.
- Sin índice único. «Cualquier índice único es un juicio de valor disfrazado de número».
- Sin atribución causal fuerte. El cruce del foro con rondas o empleo no prueba que el foro las haya causado.
- Universo de empresas: 2.103 tras normalizar nombre (marcadores descartados, sufijos fusionados con umbral 0,94). No inflar.
- Proyecciones: el título, la leyenda y la nota dicen que son proyección y con qué supuestos.
- Escritura: sin negación paralela, sin preguntas retóricas, sin frases remate, sin guiones largos.

## Qué está atado a la máquina de Hermes

- **Publicar**: `deploy.py` usa el token de Vercel que vive en `/home/nanobot/.hermes/.env`. Ese token no va en este paquete. Para publicar en una cuenta propia, cada uno usa su token, o deploya el contenido de `site/` como sitio estático.
- **Credenciales**: Google Sheets, Airtable, Linear. Nada de eso se copia acá.
- **Rutas absolutas**: los scripts tienen rutas `/home/nanobot/...` y leen archivos de `/tmp` que se copiaron a `datos/`. Hay que ajustar las rutas antes de correrlos.
- **Trabajo no guardado como script**: varios capítulos se armaron con celdas de Python en la sesión de Hermes (impacto, ranking, provincia, empleo, flujos, encordoba, cluster, fundadores). Lo que se conserva de esos pasos es el resultado en `site/` y los insumos en `datos/`. Reconstruir un capítulo desde cero lleva tiempo; lo normal es retomar el JSON.
- **LinkedIn**: bloquea la lectura de perfiles (HTTP 999). Lo que hay de trayectorias salió de prensa, bios y búsquedas.

Todo lo demás es portable: son archivos.

## Estado

- Última edición de los datos: 16 de diciembre de 2026.
- Los hallazgos de la revisión de Grok (KAL-136) están aplicados: universo 2.103, titulares sólo con confianza media/alta, Monitor con n=55/159, proyecciones rotuladas, «4.241 únicos por edición».
- Pendientes menores: fecha por aviso en la tabla de `cluster.html`; ubicar el origen de una cifra de «33%» que circuló en el estudio y que no está en los HTML.

Ver `BRIEF-para-revisar.md` para lo que se le pide a quien tome esto.
