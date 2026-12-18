# Para quien toma el Atlas

Es un sitio estático con sus datos. Se puede leer entero, cambiar un capítulo y volver a publicar sin tocar la máquina de Hermes.

## Para revisar (si el rol es segundo par de ojos)

Concentrarse en lo que puede estar mal:

1. Cifras que no cierren entre capítulos o contra la fuente citada.
2. En `fundadores.html` y `cluster.html`: toda afirmación que pase la evidencia. Las trayectorias salen de prensa, no de LinkedIn, que bloquea perfiles.
3. La lista de 63 fundadores con rol de fundador, CEO o CTO: el filtro anterior contaba «director» como «cto». Si queda alguno que no corresponde, marcarlo.
4. La proyección de empleo (1.295 por promedio, 757 por rangos) y sus supuestos.
5. El punto de partida del empleo: pico 4T23 y caída desde ahí, con la serie OEDE y SIPA mezcladas donde corresponde.
6. Cualquier frase de encuadre que suene a conclusión no sostenida. El pedido original fue «sin conclusiones boludas»: listar, no cerrar.

## Para continuar (si el rol es tomar el trabajo)

- Fecha por aviso en `cluster.html`: la tabla no dice cuándo se publicó cada aviso; los datos están en `avisos-tech-cordoba.csv` con fecha.
- Origen del «33%» que circuló en el estudio y no aparece en ningún HTML. Revisar `datos/estudio.json` y los CSV.
- Los 54 fundadores sin trayectoria anterior documentada. Requiere sesión de LinkedIn o relevamiento manual.
- Empleo por empresa: el Monitor 2026 da agregados y rangos; no hay dotación por empresa.
- Una placa con los 11 inversores mencionados en las listas: quedó como decisión pendiente.
- Los 63 fundadores son los de las listas del foro; si se consigue trayectoria, se suman a la tabla.

## Cómo contribuir sin la máquina

1. Clonar el repo.
2. Editar `site/` (HTML, JSON, CSV). Los capítulos leen sus datos de los JSON.
3. Ver en local: `cd site && python3 -m http.server 8000`.
4. Mandar un pull request o un parche con el cambio.

Para publicar en una cuenta propia: cualquier hosting estático que sirva `site/` tal cual (Vercel, Netlify, GitHub Pages).

## Lo que no se puede portar

- Los tokens de Vercel, Google y Airtable.
- El navegador con las sesiones de LinkedIn.
- Los pasos que se hicieron en celdas de Python en la sesión de Hermes. El resultado está guardado; el código no.

Se puede trabajar igual. Lo que falta de código son pocos capítulos y todos tienen el JSON final al lado.
