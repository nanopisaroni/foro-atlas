/* Navegación común del Atlas: barra fija arriba + tira de capítulos abajo. */
(function () {
  var chapters = [
    ["index.html", "Atlas", "El foro, la matriz y las rondas"],
    ["impacto.html", "Otras líneas", "Empleo, ventas y socios"],
    ["coinvertidas.html", "Cartera", "Las 89 coinvertidas de la Agencia"],
    ["ranking.html", "Ranking", "Córdoba en el mapa"],
    ["provincia.html", "Provincia", "Política, industrias y comercio"],
    ["empleo.html", "Empleo", "El stock privado registrado"],
    ["flujos.html", "Flujos", "Altas y bajas mes a mes"],
    ["empresas.html", "Empresas", "Las 2.098 de las listas"],
    ["encordoba.html", "En Córdoba", "Startups con ronda y rastro local"],
    ["seriea.html", "Serie A", "Con equipo o búsquedas en Córdoba"],
    ["cluster.html", "Cluster tech", "Oficinas y empleadores del sector"],
    ["fundadores.html", "Fundadores", "De qué empresas salen"],
    ["plata.html", "Quién pone la plata", "Arquetipos de inversor en rondas cordobesas"],
    ["semillero.html", "Semillero", "Empresas que formaron fundadores y ángeles"],
    ["puerta.html", "Puerta de entrada", "Docta Builders y las listas del foro"],
    ["fichas.html", "Fichas", "Empresas, rondas y vínculo con Córdoba"]
  ];
  var path = location.pathname.split("/").pop() || "index.html";
  if (path === "") path = "index.html";
  var idx = chapters.findIndex(function (c) { return c[0] === path; });
  if (idx < 0) idx = 0;

  if (!document.querySelector("link[rel='icon']")) {
    var icon = document.createElement("link");
    icon.rel = "icon";
    icon.href = "data:,";
    document.head.appendChild(icon);
  }

  var css = document.createElement("style");
  css.textContent = [
    ".snav{position:sticky;top:0;z-index:900;background:#f2eee4;border-bottom:1px solid #14120f;",
    "font-family:'IBM Plex Mono',ui-monospace,monospace;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase}",
    ".snav-in{max-width:1180px;margin:0 auto;padding:0 28px;display:flex;align-items:center;gap:0 14px;overflow-x:auto;scrollbar-width:none;white-space:nowrap}",
    ".snav-in::-webkit-scrollbar{display:none}",
    ".snav a{color:#6f6a60;text-decoration:none;white-space:nowrap;padding:11px 0 9px;border-bottom:2px solid transparent}",
    ".snav a:hover{color:#14120f}",
    ".snav a.on{color:#14120f;border-bottom-color:#b23a12;font-weight:500}",
    ".snav .home{color:#14120f;font-weight:600;padding-right:16px;border-right:1px solid #cfc8b8;margin-right:2px}",
    ".snav .num{opacity:.55;margin-right:4px}",
    ".cover .top{position:relative;z-index:5}",
    ".chapnav{border-top:1px solid #14120f;margin-top:0;padding:26px 0 34px;display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap}",
    ".chapnav a{display:block;text-decoration:none;color:#14120f;max-width:46%}",
    ".chapnav .k{font-family:'IBM Plex Mono',monospace;font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;color:#6f6a60;display:block;margin-bottom:6px}",
    ".chapnav .t{font-family:Fraunces,Georgia,serif;font-size:20px;font-weight:600;line-height:1.15}",
    ".chapnav .d{font-size:11.5px;color:#6f6a60;margin-top:4px}",
    ".chapnav .next{text-align:right;margin-left:auto}",
    "@media(max-width:760px){.snav-in{padding:0 18px;gap:0 12px}.snav a{padding:9px 0 7px;font-size:9.5px}.chapnav{padding:22px 28px 30px}.chapnav a{max-width:100%}.chapnav .next{text-align:left;margin-left:0}}"
  ].join("");
  document.head.appendChild(css);

  var nav = document.createElement("nav");
  nav.className = "snav";
  nav.innerHTML = '<div class="snav-in">' +
    '<a class="home" href="/">🖤 Atlas del Foro</a>' +
    chapters.map(function (c, i) {
      return '<a href="/' + c[0] + '" class="' + (i === idx ? "on" : "") + '" title="' + c[2] + '">' +
        '<span class="num">' + String(i + 1).padStart(2, "0") + '</span>' + c[1] + '</a>';
    }).join("") + '</div>';
  document.body.insertBefore(nav, document.body.firstChild);
  var active = nav.querySelector(".on");
  var bar = nav.querySelector(".snav-in");
  if (active && bar) {
    var ar = active.getBoundingClientRect(), br = bar.getBoundingClientRect();
    if (ar.right > br.right - 30) bar.scrollLeft += ar.right - br.right + 40;
    else if (ar.left < br.left + 30) bar.scrollLeft -= br.left - ar.left + 40;
  }

  var prev = chapters[(idx - 1 + chapters.length) % chapters.length];
  var next = chapters[(idx + 1) % chapters.length];
  if (chapters.length > 1 && !document.querySelector(".chapnav")) {
    var strip = document.createElement("div");
    strip.className = "wrap";
    strip.innerHTML = '<div class="chapnav">' +
      '<a href="/' + prev[0] + '"><span class="k">← Capítulo anterior</span><span class="t">' + prev[1] + '</span><span class="d">' + prev[2] + '</span></a>' +
      '<a class="next" href="/' + next[0] + '"><span class="k">Capítulo siguiente →</span><span class="t">' + next[1] + '</span><span class="d">' + next[2] + '</span></a>' +
      '</div>';
    document.body.appendChild(strip);
  }
})();
