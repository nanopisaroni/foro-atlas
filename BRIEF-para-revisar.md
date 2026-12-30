# Para quien toma el Atlas

Es un sitio estático con sus datos. Se puede leer entero, cambiar un capítulo y volver a publicar sin tocar la máquina de Hermes.

## Para revisar (si el rol es segundo par de ojos)

Concentrarse en lo que puede estar mal:

1. Cifras que no cierren entre capítulos o contra la fuente citada.
2. En `fundadores.html` y `cluster.html`: toda afirmación que pase la evidencia. Las trayectorias salen de prensa, no de LinkedIn, que bloquea perfiles.
3. La lista de fundadores con rol de fundador, CEO o CTO: el filtro viejo contaba «director» como «cto» y dejó 85. El corte de 63 todavía incluía filas sin cargo sostenible. El titular actual es 34 confirmados, con 28 dudosos listados aparte.
4. La proyección de empleo (1.295 por promedio, 757 por rangos) y sus supuestos.
5. El punto de partida del empleo: pico 4T23 y caída desde ahí, con la serie OEDE y SIPA mezcladas donde corresponde.
6. Cualquier frase de encuadre que suene a conclusión no sostenida. El pedido original fue «sin conclusiones boludas»: listar, no cerrar.

## Para continuar (si el rol es tomar el trabajo)

- Fecha por aviso en `cluster.html`: ya está, tomada de `avisos-tech-cordoba.csv`.
- El «33%» se reconstruye como 11/33 en `datos/estudio.json`. Queda anotado; no es titular.
- Los 54 fundadores sin trayectoria anterior documentada. Requiere sesión de LinkedIn o relevamiento manual.
- Empleo por empresa: el Monitor 2026 da agregados y rangos; no hay dotación por empresa.
- Una placa con los 11 inversores mencionados en las listas: quedó como decisión pendiente.
- Los fundadores confirmados de las listas del foro son 34; si se consigue trayectoria o cargo, se revisan los 28 dudosos.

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
