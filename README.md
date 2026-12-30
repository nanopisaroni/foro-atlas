# Atlas del Foro de Inversiones de Córdoba

Dieciséis capítulos estáticos sobre el Foro de Inversiones de Córdoba (2018-2026): quién fue, con qué empresas, qué rondas hubo, qué pasó con el empleo y con el cluster tech, quién financia, de qué empresas salen fundadores y ángeles, y cómo llega gente desde comunidades locales. Sin backend ni base de datos: HTML, JSON y CSV que se sirven tal cual.

Sitio publicado: https://foro-atlas.vercel.app

## Mapa

- `site/`: los 16 capítulos, `nav.js` con la barra y los datos que cada uno lee (`*.json`, `*.csv`).
- `datos/`: los insumos originales. Listas del foro por edición (CSV, sin columna de correos), directorio de startups 2026 (XLSX), universo normalizado (`universe_groups.json`, `directorio26.json`), avisos tech de LinkedIn (`avisos-tech-cordoba.csv`), coinvertidas de la Agencia, `actores.json`, `capital.json`, `estudio.json`.
- `scripts/`: pipeline, privacidad y validación. Ver `scripts/README.md`.
- `claude/`: instrucciones y skills para trabajar el repo con Claude.
- `aportes/`: plantillas para correcciones y altas, más la bandeja de consultas.

Capítulos, en orden:

1. `index.html` Atlas: el foro, la matriz y las rondas
2. `impacto.html` Otras líneas: empleo, ventas y socios
3. `coinvertidas.html` Cartera: las 89 coinvertidas de la Agencia
4. `ranking.html` Ranking: Córdoba en el mapa
5. `provincia.html` Provincia: política, industrias y comercio
6. `empleo.html` Empleo: el stock privado registrado
7. `flujos.html` Flujos: altas y bajas mes a mes
8. `empresas.html` Empresas: las 2.098 de las listas
9. `encordoba.html` En Córdoba: startups con ronda y rastro local
10. `seriea.html` Serie A: con equipo o búsquedas en Córdoba
11. `cluster.html` Cluster tech: oficinas y empleadores del sector
12. `fundadores.html` Fundadores: de qué escuelas salieron y por dónde pasaron
13. `plata.html` Quién pone la plata: arquetipos de inversor
14. `semillero.html` Semillero: empresas que formaron fundadores y ángeles
15. `puerta.html` Puerta de entrada: Docta Builders y las listas del foro
16. `fichas.html` Fichas: empresas, rondas, validación y candidatas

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
- Universo de empresas: 2.098 tras normalizar nombre y unificar ADDventure. El corte anterior era 2.103. No inflar.
- Proyecciones: el título, la leyenda y la nota dicen que son proyección y con qué supuestos.
- Escritura: sin negación paralela, sin preguntas retóricas, sin frases remate, sin guiones largos.

## Privacidad

El repo es público. No se publican correos ni teléfonos personales. Las listas del foro ya no tienen columna de email. Comprobar con:

```
python3 scripts/verificar_privacidad.py
```

Los correos siguen en el historial de git. Para borrarlos del todo hace falta reescribir historia o pasar el repo a privado.

## Trabajar con Claude

La carpeta `claude/` tiene `INSTRUCCIONES.md` y tres skills:

- `revisar-cifra-atlas`
- `sumar-dato-atlas`
- `proponer-capitulo-atlas`

Los aportes nuevos van a `aportes/` y se validan con `python3 scripts/validar_aportes.py`.

## Qué queda atado a la máquina original

- **Publicar**: el deploy original usaba un token que no está en este paquete. Para publicar, cada uno usa su hosting estático sobre `site/`.
- **Credenciales**: Google Sheets, Airtable, Linear. Nada de eso se copia acá.
- **LinkedIn**: bloquea la lectura de perfiles (HTTP 999). Lo que hay de trayectorias salió de prensa, bios y búsquedas.

Todo lo demás es portable: son archivos.

## Estado

- Universo: 2.098 empresas. ADDventure unificado (7 variantes, 22 registros).
- Fundadores de las listas: 34 roles confirmados, 28 dudosos, 1 excluido (antes 63).
- El 33% se reconstruye como 11/33 inversores únicos de las nueve rondas con asistencia estrictamente anterior. No se usa como titular.
- Monitor: capital n=55/163; empleados n=55/159.
- Proyección de empleo: 1.295 por promedio, 757 por rangos.
- Serie de empleo: pico en 4T23.

Ver `BRIEF-para-revisar.md` para lo que se le pide a quien tome esto.
