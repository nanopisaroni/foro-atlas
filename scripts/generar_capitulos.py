#!/usr/bin/env python3
"""Arma plata.json, semillero.json y puerta.json a partir de datos ya publicados."""
from __future__ import annotations

import csv
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


ARQUETIPO = {
    "angeles": "Ángeles y clubes de ángeles",
    "vc_regional": "VCs locales y regionales",
    "fondo_global": "Fondos globales",
    "familiar": "Grupos familiares y empresarios",
    "corporativo": "Corporativos y bancos",
    "publico": "Sector público y desarrollo",
}

# Clasificación explícita. Si un nombre no está, queda 'sin clasificar'.
MAPA = {
    "tiger global": "fondo_global",
    "carao ventures": "vc_regional",
    "jam fund": "fondo_global",
    "flexport": "corporativo",
    "fundersclub": "fondo_global",
    "vast vc": "vc_regional",
    "fen ventures": "vc_regional",
    "kalei ventures": "vc_regional",
    "kalei": "vc_regional",
    "incutex": "vc_regional",
    "latitud": "vc_regional",
    "fnv": "vc_regional",
    "noa capital": "vc_regional",
    "noa": "vc_regional",
    "first check": "vc_regional",
    "dalus capital": "vc_regional",
    "dalus": "vc_regional",
    "draper associates": "fondo_global",
    "vitamin c": "vc_regional",
    "vitaminoc": "vc_regional",
    "draper cygnus": "vc_regional",
    "meet capital": "vc_regional",
    "angeles y family offices": "familiar",
    "angeles": "angeles",
    "global founders capital": "fondo_global",
    "canvas ventures": "fondo_global",
    "canvas": "fondo_global",
    "magma partners": "vc_regional",
    "magma": "vc_regional",
    "lotux vc": "vc_regional",
    "lotux": "vc_regional",
    "h20": "vc_regional",
    "bid": "publico",
    "agencia cordoba innovar": "publico",
    "agencia cordoba innovar y emprender": "publico",
    "enlace": "angeles",
    "boost": "vc_regional",
    "venture do": "vc_regional",
    "sandbox": "vc_regional",
    "emerald technology ventures": "fondo_global",
    "emerald": "fondo_global",
    "yield lab": "vc_regional",
    "salkantay": "vc_regional",
    "salkantay ventures": "vc_regional",
    "kamay ventures": "corporativo",
    "kamay": "corporativo",
    "ithink vc": "vc_regional",
    "ithink": "vc_regional",
    "y combinator": "fondo_global",
    "alaya capital": "vc_regional",
    "alaya": "vc_regional",
    "endeavor argentina": "publico",
    "endeavor": "publico",
    "draper": "vc_regional",
    "nxtp": "vc_regional",
    "xperiment": "vc_regional",
    "wayra": "corporativo",
    "ewa capital": "vc_regional",
    "acelerar espana": "publico",
    "500 global": "fondo_global",
    "start up chile": "publico",
    "sf500": "vc_regional",
    "emerging ventures fund": "vc_regional",
    "explorer latam vc": "vc_regional",
    "meli fund": "corporativo",
    "inversores angeles s d": "angeles",
    "addventure": "angeles",
    "blue bear capital": "fondo_global",
    "zoma capital": "familiar",
    "sancor seguros ventures": "corporativo",
    "byma": "corporativo",
}


def split_inversores(texto: str) -> list[str]:
    if not texto or texto.strip().lower() in {"sin dato", "sin dato público", "sin dato publico"}:
        return []
    parts = re.split(r",| y |/", texto)
    out = []
    for p in parts:
        p = re.sub(r"\(lead\)", "", p, flags=re.I).strip(" .")
        if p:
            out.append(p)
    return out


def clasificar(nombre: str) -> str:
    k = norm(nombre)
    if k in MAPA:
        return MAPA[k]
    for key, val in MAPA.items():
        if key in k or k in key:
            return val
    if "angel" in k:
        return "angeles"
    if "family" in k:
        return "familiar"
    if "agencia" in k or "bid" in k or "municipal" in k:
        return "publico"
    return "sin_clasificar"


def build_plata():
    cap = json.loads((ROOT / "datos" / "capital.json").read_text(encoding="utf-8"))
    coins = json.loads((ROOT / "datos" / "coinvertidas.json").read_text(encoding="utf-8"))
    actores = json.loads((ROOT / "datos" / "actores.json").read_text(encoding="utf-8"))["actores"]

    rondas = []
    for r in cap["rondas"]:
        invs = split_inversores(r.get("inversores") or "")
        rondas.append({
            "empresa": r["empresa"],
            "anio": r["anio"],
            "etapa": r["etapa"],
            "monto_usd_m": r["monto_usd_m"],
            "inversores": invs,
            "fuente": r["fuente"],
            "confianza": r["confianza"],
            "origen": "datos/capital.json rondas",
        })

    extras = []
    for e in cap["empresas"]:
        if any(x["empresa"] == e["empresa"] for x in rondas):
            continue
        invs = split_inversores(e.get("inversores") or "")
        if not invs:
            continue
        extras.append({
            "empresa": e["empresa"],
            "anio": e.get("primera_ronda"),
            "etapa": e.get("estado_dato"),
            "monto_usd_m": e.get("capital_usd_m"),
            "inversores": invs,
            "fuente": "datos/capital.json empresas",
            "confianza": "declarado" if e.get("estado_dato") else "sin dato",
            "origen": "datos/capital.json empresas",
        })

    por = {k: {"id": k, "nombre": v, "inversores": {}, "rondas": []} for k, v in ARQUETIPO.items()}
    por["sin_clasificar"] = {"id": "sin_clasificar", "nombre": "Sin clasificar", "inversores": {}, "rondas": []}

    def add(ronda, inv):
        arq = clasificar(inv)
        bucket = por[arq]
        bucket["inversores"].setdefault(inv, {"nombre": inv, "rondas": []})
        label = f"{ronda['empresa']} {ronda['anio'] or ''}".strip()
        if label not in bucket["inversores"][inv]["rondas"]:
            bucket["inversores"][inv]["rondas"].append(label)
        if label not in bucket["rondas"]:
            bucket["rondas"].append(label)

    for ronda in rondas + extras:
        for inv in ronda["inversores"]:
            add(ronda, inv)

    # Agencia: coinvertidas nominadas
    por["publico"]["coinvertidas_n"] = len(coins)
    por["publico"]["coinvertidas_fuente"] = "datos/coinvertidas.json, 89 nombres reconstruidos"

    # ADDventure as club, from foro lists after merge
    por["angeles"]["inversores"].setdefault("ADDventure", {
        "nombre": "ADDventure",
        "rondas": [],
        "nota": "Club de ángeles. En datos/capital.json no hay una ronda de las nueve con ADDventure como inversor nominado. El portfolio público citado en el relevamiento de ángeles nombra 12 invertidas en 2022, más Uiflou y Teramot. Esas rondas no están todas en capital.json.",
    })

    resumen = []
    for key, bucket in por.items():
        invs = list(bucket["inversores"].values())
        resumen.append({
            "id": key,
            "nombre": bucket["nombre"],
            "n_inversores": len(invs),
            "n_rondas": len(bucket["rondas"]),
            "inversores": invs,
            "rondas": bucket["rondas"],
            "extra": {k: bucket[k] for k in bucket if k not in {"id", "nombre", "inversores", "rondas"}},
        })

    actores_inv = [
        {"nombre": a["nombre"], "tipo": a["tipo"], "operaciones": a.get("operaciones"), "roles": a.get("roles")}
        for a in actores
        if "inversor" in (a.get("roles") or []) or a["tipo"] in {"Fondo VC", "Inversor semilla", "Ángeles", "Corporate VC", "DFI", "Banca", "Aceleradora"}
    ]

    return {
        "n_rondas_con_monto": len(cap["rondas"]),
        "n_empresas_capital": len(cap["empresas"]),
        "oficial": cap["oficial"],
        "arquetipos": resumen,
        "rondas": rondas,
        "empresas_extra": extras,
        "actores_inversores_n": len(actores_inv),
        "fuentes": [
            "datos/capital.json",
            "datos/actores.json",
            "datos/coinvertidas.json",
            "datos/estudio.json",
            cap["oficial"]["fuente"],
        ],
        "nota": "Una ronda puede contar en más de un arquetipo. Los conteos son de nombres nominados en las fuentes, no un censo de cheques. Sin logos.",
    }


def build_semillero():
    F = json.loads((ROOT / "site" / "fundadores.json").read_text(encoding="utf-8"))
    vinculos = []
    for r in F["rows"]:
        if r.get("p") and r.get("s") not in {"Sin empleo previo", "Familia"}:
            vinculos.append({
                "origen": r["s"],
                "destino": r["e"],
                "personas": r["f"],
                "detalle": r["p"],
                "fuente": r["fu"],
                "confianza": r["c"],
                "tipo": "fundador",
                "sigue_activa": "sin dato en esta tabla",
            })
    # ángeles / operadores con fuente en el mapa público adjunto
    extras = [
        {
            "origen": "CoreBI",
            "destino": "NowVertical (comprador)",
            "personas": "Mauricio Pinto",
            "detalle": "Cofundador de CoreBI. NowVertical anunció la compra el 17/2/2022. Actividad ángel: no verificada en fuente pública.",
            "fuente": "https://www.nowvertical.com/es-ar/news-and-media/nowvertical-group-closes-acquisition-of-corebi",
            "confianza": "alta para el exit; ángel no verificado",
            "tipo": "operador / exit",
            "sigue_activa": "CoreBI opera como NowVertical ES",
        },
        {
            "origen": "Eureka Labs",
            "destino": "Jobsity (comprador)",
            "personas": "Nicolás Ramos",
            "detalle": "CEO de Eureka Labs. Jobsity anunció la adquisición el 1/6/2026. No se verificó si Ramos era accionista. Actividad ángel: no verificada.",
            "fuente": "https://www.jobsity.com/insights/press-releases/jobsity-announces-strategic-acquisition-of-eureka-labs-expanding-scale-and-strengthening-its-position-as-a-leading-nearshore-talent-partner",
            "confianza": "alta para el anuncio de compra",
            "tipo": "operador / exit",
            "sigue_activa": "Eureka Labs pasa a Jobsity según el comunicado",
        },
        {
            "origen": "SocialTools",
            "destino": "Wibond y otras (ángel declarado)",
            "personas": "Lucas Emma; Germán Merlo",
            "detalle": "SocialTools vendida a Wired Investors. Emma figura como ángel de Wibond en 2022. Merlo declara Procens y publica.la.",
            "fuente": "https://www.iproup.com/innovacion/6753-german-merlo-lucas-emma-wired-investors-Emprendedores-cordobeses-venden-su-empresa-a-un-fondo-de-EE-UU- ; https://www.incutex.com.ar/blog/wibond-cierra-una-ronda-de-inversion-por-usd-2-25-millones-con-el-cofundador",
            "confianza": "alta para el exit; media para portfolios autodeclarados",
            "tipo": "ángel",
            "sigue_activa": "SocialTools fue adquirida",
        },
        {
            "origen": "VN Global",
            "destino": "Ualabee, BASTÓ, Pampa Start",
            "personas": "Luciano Nicora",
            "detalle": "Fundador de VN Global, vendida a Prosegur. Ángel de Ualabee 2019 y BASTÓ 2020. GP de Pampa Start.",
            "fuente": "https://infonegocios.info/nota-principal/de-los-creadores-de-miautobus-llega-ualabee-una-solucion-a-los-problemas-de-movilidad-nicora-postay-rabbat-y-gandara-los-inversionistas",
            "confianza": "alta",
            "tipo": "ángel",
            "sigue_activa": "Ualabee figura en el Monitor y en listas del foro",
        },
        {
            "origen": "IncluIT",
            "destino": "BASTÓ; Pampa Start",
            "personas": "Rafael Ibáñez",
            "detalle": "Fundador de IncluIT, vendida a Avenga. Nombrado entre ángeles y advisors de BASTÓ en 2020.",
            "fuente": "https://www.puntoapunto.com.ar/adelanto-de-pap-la-multinacional-avenga-compro-techi-cordobesa-de-800-empleados",
            "confianza": "media-alta",
            "tipo": "ángel",
            "sigue_activa": "IncluIT fue adquirida",
        },
        {
            "origen": "Deep Vision AI",
            "destino": "Anyone AI",
            "personas": "Agustín Caverzasi",
            "detalle": "Anyone AI, pre-semilla 2022. El fundador figura en listas del foro 2026 como CEO.",
            "fuente": "site/fundadores.json; https://latamlist.com/anyone-ai-secures-1-5-million-pre-seed-round/",
            "confianza": "media",
            "tipo": "fundador",
            "sigue_activa": "Anyone AI figura en capital.json",
        },
        {
            "origen": "ClickyPass",
            "destino": "Wibond",
            "personas": "Ezequiel Bucai",
            "detalle": "Cofundó y vendió ClickyPass antes de Wibond.",
            "fuente": "site/fundadores.json",
            "confianza": "media",
            "tipo": "fundador",
            "sigue_activa": "Wibond figura en capital.json",
        },
        {
            "origen": "Santex",
            "destino": "Exomindset; Incutex",
            "personas": "Eduardo Coll",
            "detalle": "Más de una década en Santex; cofundador de Incutex.",
            "fuente": "La Voz, 05/04/2024",
            "confianza": "alta",
            "tipo": "fundador / operador",
            "sigue_activa": "sin dato de Exomindset en este corte",
        },
    ]
    # evitar duplicar Anyone AI / Wibond si ya están en rows
    seen = {(norm(v["origen"]), norm(v["destino"]), norm(v["personas"])) for v in vinculos}
    for e in extras:
        key = (norm(e["origen"]), norm(e["destino"]), norm(e["personas"]))
        if key not in seen:
            vinculos.append(e)

    origenes = defaultdict(list)
    for v in vinculos:
        origenes[v["origen"]].append(v["destino"])

    return {
        "n_vinculos": len(vinculos),
        "n_origenes": len(origenes),
        "piso": True,
        "vinculos": vinculos,
        "origenes": [{"origen": k, "n": len(v), "destinos": v} for k, v in sorted(origenes.items(), key=lambda kv: (-len(kv[1]), kv[0]))],
        "fuentes": [
            "site/fundadores.json",
            "uploads/angeles-cordoba.md (mapa público de ángeles, corte 15/12/2026)",
            "datos/capital.json",
        ],
        "nota": "Es un piso: solo vínculos con fuente. No es un total de spin-offs. También hay que mirar cuántas empresas de destino siguen activas; en varias filas ese dato no está.",
        "cita": {
            "wef": "World Economic Forum, sobre el aporte de una empresa con VC al ecosistema que deja.",
            "rappi": "Esteban Gutiérrez, sobre la red de exempleados de Rappi. Se usa como analogía de método, no como dato de Córdoba.",
        },
    }


def build_puerta():
    names = [
        {"nombre": "Mariano Miles", "docta": 76, "foro": []},
        {"nombre": "Ignacio García", "docta": 3, "foro": []},
        {"nombre": "Leandro Teitelman", "docta": 78, "foro": []},
        {"nombre": "Enrique Dutra", "docta": 63, "foro": []},
        {"nombre": "Valentino Galfré", "docta": 4, "foro": []},
        {"nombre": "Franco Colares", "docta": 62, "foro": []},
        {"nombre": "Santiago Villarruel", "docta": 32, "foro": []},
    ]
    aliases = {
        "Mariano Miles": ["mariano miles"],
        "Ignacio García": ["ignacio garcia"],
        "Leandro Teitelman": ["leandro teitelman", "leandro juarez teitelman"],
        "Enrique Dutra": ["enrique dutra", "enrique gustavo dutra"],
        "Valentino Galfré": ["valentino galfre"],
        "Franco Colares": ["franco colares", "franco emmanuel colares"],
        "Santiago Villarruel": ["santiago villarruel"],
    }
    rows = []
    for y in ["2018", "2019", "2022", "2023", "2024", "2025", "2026"]:
        with (ROOT / "datos" / "foro-ediciones" / f"{y}.csv").open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                rows.append((y, r))

    verificados = []
    for item in names:
        hits = []
        for y, r in rows:
            pn = norm(r.get("persona"))
            if pn in aliases[item["nombre"]] or any(pn == a for a in aliases[item["nombre"]]):
                hits.append({"anio": y, "empresa": r.get("empresa"), "cargo": r.get("cargo")})
        nota = ""
        if item["nombre"] == "Ignacio García":
            nota = "Hay más de un Ignacio García en las listas. El cruce con Retrip 2025 se apoya también en La Voz (15/7/2025). En 2026 figura Ignacio Garcia con Empirical LLC, AI Engineer."
        if item["nombre"] == "Franco Colares":
            nota = "En 2023 figura con ArgyLabs. En 2025 hay un Franco Emmanuel Colares con Hospital Córdoba; no se afirma que sea la misma persona."
        verificados.append({
            "nombre": item["nombre"],
            "docta": item["docta"],
            "en_foro": bool(hits),
            "apariciones": hits,
            "nota": nota,
            "evidencia": "declarado",
        })

    proyectos = [
        {"proyecto": "Restonline", "persona": "Juan Pablo González", "docta": 75, "que": "SaaS de gestión para restaurantes. Métricas publicadas por la empresa.", "ronda": "sin ronda pública hallada", "fuente": "https://www.restonline.com.ar", "evidencia": "declarado"},
        {"proyecto": "IURA", "persona": "Dario Volkmann", "docta": 53, "que": "Legaltech SaaS. Convenio publicado con el Colegio de Abogados de San Isidro.", "ronda": "sin ronda pública hallada", "fuente": "https://iura.ar", "evidencia": "declarado"},
        {"proyecto": "Suplai Sales / Provendia", "persona": "Mariano Miles", "docta": 76, "que": "IA para ventas de distribuidoras. En Lanzadera figura como CMO; en el Foro 2026, CEO.", "ronda": "sin ronda pública hallada", "fuente": "https://lanzadera.es/startups/suplai-sales-ia-para-distribuidores-inteligentes/", "evidencia": "declarado"},
        {"proyecto": "Ualabee", "persona": "Luis Lenta", "docta": 84, "que": "Movilidad. CTO en la comunidad. Acumulado público ~US$ 1,2 M.", "ronda": "seed US$ 500 mil en 2025, según el relevamiento de capital", "fuente": "datos/capital.json; ecosistema-no-invertidas.md", "evidencia": "verificado en notas previas"},
        {"proyecto": "Habita", "persona": "Renzo Battaglino", "docta": 85, "que": "Software para inmobiliarias. El portfolio del autor habla de unos 400 usuarios.", "ronda": "sin ronda pública hallada", "fuente": "https://habita.ar", "evidencia": "declarado"},
        {"proyecto": "Retrip", "persona": "Ignacio García", "docta": 3, "que": "IA para agencias de viajes. La Voz nombra el equipo.", "ronda": "sin ronda pública hallada", "fuente": "https://www.lavoz.com.ar/ciudadanos/retrip-la-startup-cordobesa-que-busca-transformar-el-trabajo-de-las-agencias-de-viajes/", "evidencia": "verificado"},
        {"proyecto": "Córdoba MCP", "persona": "Franco Colares", "docta": 62, "que": "Servidor MCP con datos abiertos. Repo público MIT.", "ronda": "sin ronda pública hallada", "fuente": "https://github.com/francocolares/cordoba-mcp", "evidencia": "verificado"},
    ]

    return {
        "comunidad": {
            "nombre": "Docta Builders",
            "url": "https://doctabuilders.tech/",
            "perfiles": 86,
            "corte": "21/12/2026",
            "fuente": "uploads/docta-builders.md, directorio público https://doctabuilders.tech/builders",
        },
        "en_foro_n": sum(1 for v in verificados if v["en_foro"]),
        "en_foro": verificados,
        "proyectos": proyectos,
        "rondas_publicas_en_comunidad": 1,
        "nota": "Solo nombres y datos públicos. El cruce usa las listas por edición sin correos. 7 de 86 perfiles aparecen en alguna lista del foro, con las salvedades de homónimos. Una sola startup de la comunidad tiene ronda pública en este corte: Ualabee, y ya estaba mapeada.",
        "fuentes": [
            "datos/foro-ediciones/*.csv",
            "uploads/docta-builders.md",
            "https://doctabuilders.tech/",
        ],
    }


def main():
    site = ROOT / "site"
    plata = build_plata()
    sem = build_semillero()
    pue = build_puerta()
    (site / "plata.json").write_text(json.dumps(plata, ensure_ascii=False, indent=1), encoding="utf-8")
    (site / "semillero.json").write_text(json.dumps(sem, ensure_ascii=False, indent=1), encoding="utf-8")
    (site / "puerta.json").write_text(json.dumps(pue, ensure_ascii=False, indent=1), encoding="utf-8")
    print("plata arquetipos:")
    for a in plata["arquetipos"]:
        print(f"  {a['nombre']}: inversores {a['n_inversores']} rondas {a['n_rondas']}")
        if a["id"] == "sin_clasificar":
            print("   ", [i["nombre"] for i in a["inversores"]])
    print("semillero vinculos", sem["n_vinculos"], "origenes", sem["n_origenes"])
    print("puerta en foro", pue["en_foro_n"])
    for v in pue["en_foro"]:
        print(" ", v["nombre"], v["en_foro"], v["apariciones"])


if __name__ == "__main__":
    main()
