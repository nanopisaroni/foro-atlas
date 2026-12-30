#!/usr/bin/env python3
"""Arma fichas, validación, faltantes y la sección de universidades del Semillero."""
from __future__ import annotations

import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def dump(path, data):
    (ROOT / path).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


FICHAS = [
    {
        "empresa": "clicOH",
        "descripcion": "Logística y envíos para comercio electrónico en América Latina.",
        "anio_fundacion": 2018,
        "fundadores": ["Agustín Novillo Saravia", "Emiliano Segura", "Juan Altamirano"],
        "sector": "Logística",
        "rondas": [
            {"ronda": "Serie A", "fecha": "2022-05", "monto": "US$ 25 M", "lideres": "Tiger Global", "inversores": "JAM Fund, Flexport, FundersClub, Vast VC", "fuente": "https://www.bloomberglinea.com/2022/05/23/startup-cordobesa-clicoh-cierra-ronda-por-us25-millones-y-apunta-a-colombia/", "nivel": "verificado"}
        ],
        "inversores": ["Tiger Global", "JAM Fund", "Flexport", "FundersClub", "Vast VC"],
        "traccion": "Bloomberg Línea, 23/5/2022: operaciones en Argentina, México, Chile y Uruguay, y acumulado de US$ 33 M desde el inicio.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Fundada en la ciudad de Córdoba, según Bloomberg Línea.",
        "nivel_evidencia": "verificado",
        "fuentes": ["https://www.bloomberglinea.com/2022/05/23/startup-cordobesa-clicoh-cierra-ronda-por-us25-millones-y-apunta-a-colombia/"],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Kilimo",
        "descripcion": "Gestión de riego y financiamiento de ahorro de agua en agricultura.",
        "anio_fundacion": 2014,
        "fundadores": ["Jairo Trad"],
        "sector": "Agtech",
        "rondas": [
            {"ronda": "Serie A", "fecha": "2024-07", "monto": "US$ 7,5 M", "lideres": "Emerald Technology Ventures", "inversores": "Yield Lab, Salkantay, Kamay, iThink", "fuente": "https://www.lavoz.com.ar/negocios/la-cordobesa-kilimo-sigue-levantando-capital-recaudo-us-75-millones-en-una-nueva-ronda-de-inversion/", "nivel": "verificado"}
        ],
        "inversores": ["Emerald Technology Ventures", "Yield Lab", "Salkantay", "Kamay", "iThink"],
        "traccion": "World Bank Connect4Impact, 22/11/2023: más de 2.000 productores en 6 países. La cifra es anterior a la Serie A.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "La Voz la presenta como la cordobesa Kilimo. El sitio de la empresa ubica a Jairo Trad como CEO.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.lavoz.com.ar/negocios/la-cordobesa-kilimo-sigue-levantando-capital-recaudo-us-75-millones-en-una-nueva-ronda-de-inversion/",
            "https://kilimo.com/nosotros/",
        ],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Wibond",
        "descripcion": "Infraestructura fintech y pagos en cuotas sin tarjeta.",
        "anio_fundacion": 2019,
        "fundadores": ["Ezequiel Bucai"],
        "sector": "Fintech",
        "rondas": [
            {"ronda": "Extensión de seed", "fecha": "2022-06", "monto": "US$ 6 M", "lideres": "sin un único líder en la nota", "inversores": "Fen Ventures, Kalei, Incutex, Latitud, Y Combinator y otros nombrados en la nota", "fuente": "https://eleconomista.com.ar/negocios/wibond-cerro-ronda-inversiones-us-6-millones-n54429", "nivel": "verificado"}
        ],
        "inversores": ["Fen Ventures", "Kalei", "Incutex", "Latitud", "Y Combinator"],
        "traccion": "El Economista, 30/6/2022: más de 300 tiendas adheridas. Y Combinator lista sede en Córdoba.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "El Economista la llama fintech cordobesa. Y Combinator: Location Córdoba, Argentina.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://eleconomista.com.ar/negocios/wibond-cerro-ronda-inversiones-us-6-millones-n54429",
            "https://www.ycombinator.com/companies/wibond",
        ],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Avedian",
        "descripcion": "Datos e inteligencia artificial para hospitales, aseguradoras y gestión clínica.",
        "anio_fundacion": 2017,
        "fundadores": ["Guillermo Tabares", "Pablo Tabares", "Facundo Tabares"],
        "sector": "Healthtech",
        "rondas": [
            {"ronda": "Ronda 2025", "fecha": "2025-11", "monto": "US$ 2,2 M", "lideres": "Meet Capital", "inversores": "ángeles y family offices", "fuente": "https://www.latamrepublic.com/avedian-raises-usd-2-2m-led-by-meet-capital-to-accelerate-its-global-healthtech-expansion/", "nivel": "verificado"}
        ],
        "inversores": ["Meet Capital"],
        "traccion": "iProUP, 15/11/2025: equipo de 45 personas.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "iProUP presenta a los fundadores como graduados de la UNC y describe el origen en un sanatorio familiar.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.latamrepublic.com/avedian-raises-usd-2-2m-led-by-meet-capital-to-accelerate-its-global-healthtech-expansion/",
            "https://www.iproup.com/economia-digital/61818-argentinos-usan-ia-y-big-data-para-revolucionar-la-salud",
        ],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Anyone AI",
        "descripcion": "Formación de talento en machine learning y datos para empleadores.",
        "anio_fundacion": 2022,
        "fundadores": ["Agustín Caverzasi", "Rafael Szuminski"],
        "sector": "Edtech / IA",
        "rondas": [
            {"ronda": "Pre-seed", "fecha": "2022-06", "monto": "US$ 1,5 M", "lideres": "Global Founders Capital", "inversores": "Canvas Ventures, Latitud, Magma Partners, Lotux VC, H20", "fuente": "https://latamlist.com/anyone-ai-secures-1-5-million-pre-seed-round/", "nivel": "verificado"}
        ],
        "inversores": ["Global Founders Capital", "Canvas Ventures", "Latitud", "Magma Partners", "Lotux VC", "H20"],
        "traccion": "FAMAF reproduce una nota donde Caverzasi habla de más de 250 personas capacitadas. Es una declaración de la empresa en esa nota.",
        "estado": "activa",
        "vinculo_cordoba": "fundadores",
        "vinculo_detalle": "Caverzasi hizo la tesis de ingeniería en la UNC. YesPress describe desarrollo en Córdoba y sede comercial afuera. El tracker la contaba como empresa de Córdoba.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://latamlist.com/anyone-ai-secures-1-5-million-pre-seed-round/",
            "https://yespress.io/agustin-caverzasi",
        ],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Nippy",
        "descripcion": "Beneficios y servicios para trabajadores de plataformas.",
        "anio_fundacion": 2019,
        "fundadores": ["Diego Amondaray", "Florencia Moroni"],
        "sector": "Workertech",
        "rondas": [
            {"ronda": "Pre-seed", "fecha": "2023-01", "monto": "US$ 1 M", "lideres": "sin un único líder en la nota", "inversores": "BID, Agencia Córdoba Innovar, Enlace, Boost, Venture Do, Sandbox", "fuente": "https://techla.pro/2023/01/30/nippy-levanta-su-ronda-pre-seed-para-ayudar-a-trabajadores-independientes/", "nivel": "verificado"}
        ],
        "inversores": ["BID", "Agencia Córdoba Innovar", "Enlace", "Boost", "Venture Do", "Sandbox"],
        "traccion": "sin cifra de usuarios con fuente en este corte",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "El tracker la ubica en Río Cuarto. El Cronista, 9/5/2022, dice que Amondaray se mudó a Córdoba.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://techla.pro/2023/01/30/nippy-levanta-su-ronda-pre-seed-para-ayudar-a-trabajadores-independientes/",
            "https://www.cronista.com/infotechnology/entreprenerds/es-abogado-creo-una-plataforma-de-beneficios-para-trabajadores-de-apps-y-busca-us-10-m-para-crecer/",
        ],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Wise CX",
        "descripcion": "Plataforma de atención al cliente omnicanal y agentes de IA.",
        "anio_fundacion": 2012,
        "fundadores": ["David Cabrera", "Pablo Cavallo"],
        "sector": "SaaS",
        "rondas": [
            {"ronda": "Reinversión de Wayra", "fecha": "2025-02", "monto": "monto no publicado", "lideres": "Wayra", "inversores": "Wayra", "fuente": "https://www.telefonica.com/es/sala-comunicacion/prensa/wayra-refuerza-apuesta-wise-cx-impulsar-crecimiento-brasil-espana/", "nivel": "verificado"}
        ],
        "inversores": ["Wayra", "EWA Capital", "Acelerar España", "500 Global"],
        "traccion": "Telefónica, 13/2/2025: ingresos recurrentes anuales de US$ 16 M en 2024, y más de 1.500 clientes. Endeavor, 5/8/2026: más de 160 colaboradores.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Casa matriz en Las Varillas. Endeavor describe operación entre Córdoba capital y Las Varillas.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.telefonica.com/es/sala-comunicacion/prensa/wayra-refuerza-apuesta-wise-cx-impulsar-crecimiento-brasil-espana/",
            "https://www.endeavor.org.ar/blog-article-novedades-wisecx-scaleup-endeavor-crecimiento-exito-telecomunicaciones/",
        ],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Splight",
        "descripcion": "Software para operar redes eléctricas y sumar capacidad de transmisión.",
        "anio_fundacion": 2021,
        "fundadores": ["Thomas Vadora", "Fernando Llaver", "Carlos Caldart"],
        "sector": "Energía",
        "rondas": [
            {"ronda": "Primera ronda", "fecha": "sin mes en Forbes", "monto": "US$ 1,5 M", "lideres": "Draper Cygnus", "inversores": "Draper Cygnus", "fuente": "https://www.forbesargentina.com/negocios/renuncio-su-trabajo-argentina-mudo-silicon-valley-levanto-us-265-millones-su-startup-energia-n91291", "nivel": "declarado"},
            {"ronda": "SAFE", "fecha": "2025-08", "monto": "US$ 12,4 M", "lideres": "Blue Bear Capital", "inversores": "ZOMA Capital", "fuente": "https://www.prnewswire.com/news-releases/splight-raises-12-4m-to-expand-transmission-capacity-with-machine-learning-amid-surging-demand-from-data-centers-and-utilities-302538185.html", "nivel": "verificado"}
        ],
        "inversores": ["Draper Cygnus", "Blue Bear Capital", "ZOMA Capital"],
        "traccion": "Forbes Argentina, mayo 2026: acumulado US$ 26,5 M, más de 80 empleados, clientes Amazon, Enel y Acciona.",
        "estado": "activa",
        "vinculo_cordoba": "fundadores",
        "vinculo_detalle": "Sede en San Francisco. Vadora es cordobés y egresado de la UNC. Llaver es de Rivadavia, Mendoza.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.prnewswire.com/news-releases/splight-raises-12-4m-to-expand-transmission-capacity-with-machine-learning-amid-surging-demand-from-data-centers-and-utilities-302538185.html",
            "https://famaf.unc.edu.ar/la-facultad/institucional/secretar%C3%ADas/prosecretar%C3%ADa-de-comunicaci%C3%B3n-y-divulgaci%C3%B3n-cient%C3%ADfica/thomas-vadora-ofreciendo-soluciones-a-empresas-de-energ%C3%ADas-renovables-utilizando-inteligencia-artificial/",
        ],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Satellites on Fire",
        "descripcion": "Detección de incendios con satélites, cámaras e inteligencia artificial.",
        "anio_fundacion": 2020,
        "fundadores": ["Franco Rodríguez Viau", "Joaquín Chamo", "Ulises López Pacholczak"],
        "sector": "Climatech",
        "rondas": [
            {"ronda": "Seed", "fecha": "2026-04", "monto": "US$ 2,7 M", "lideres": "Dalus Capital", "inversores": "Draper Associates, Vitamin C, Draper Cygnus", "fuente": "https://www.lanacion.com.ar/economia/campo/tiene-22-anos-y-es-ceo-creo-un-sistema-que-detecta-incendios-forestales-antes-que-la-nasa-y-levanto-nid07042026/", "nivel": "verificado"}
        ],
        "inversores": ["Dalus Capital", "Draper Associates", "Vitamin C", "Draper Cygnus"],
        "traccion": "LA NACION, 7/4/2026: antes de esta ronda habían levantado US$ 900.000.",
        "estado": "activa",
        "vinculo_cordoba": "fundadores",
        "vinculo_detalle": "El origen del proyecto son los incendios de las sierras de Córdoba. Los fundadores estudiaron en la Escuela Técnica ORT de Buenos Aires. La sede publicada no es Córdoba.",
        "nivel_evidencia": "verificado",
        "fuentes": ["https://www.lanacion.com.ar/economia/campo/tiene-22-anos-y-es-ceo-creo-un-sistema-que-detecta-incendios-forestales-antes-que-la-nasa-y-levanto-nid07042026/"],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Sytex",
        "descripcion": "Software de gestión de obras e infraestructura de campo.",
        "anio_fundacion": None,
        "fundadores": ["Juan Álvarez", "Juanjo Ferrero", "Federico García Dura", "Mariano Lisiotti"],
        "sector": "SaaS",
        "rondas": [
            {"ronda": "Seed", "fecha": "2022", "monto": "US$ 0,5 M", "lideres": "Y Combinator", "inversores": "Y Combinator", "fuente": "https://seedtable.com/companies/sytex", "nivel": "declarado"}
        ],
        "inversores": ["Y Combinator"],
        "traccion": "sin cifra de clientes con fuente primaria en este corte",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "El tracker y el Monitor la ubican en Córdoba. El monto sale de un agregador, no de un comunicado.",
        "nivel_evidencia": "declarado",
        "fuentes": ["https://www.ycombinator.com/companies/sytex", "https://seedtable.com/companies/sytex"],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Filadd",
        "descripcion": "Clases de apoyo y preparación de exámenes.",
        "anio_fundacion": None,
        "fundadores": ["Guillermo Bruchmann", "Agustín Trombotto", "Nicolás Ferrer", "Joaquín Olmedo"],
        "sector": "Edtech",
        "rondas": [
            {"ronda": "Seed", "fecha": "2021", "monto": "US$ 0,325 M acumulado", "lideres": "sin líder único en la ficha", "inversores": "Alaya Capital, Incutex, Y Combinator, Endeavor Argentina", "fuente": "https://seedtable.com/companies/filadd", "nivel": "declarado"}
        ],
        "inversores": ["Alaya Capital", "Incutex", "Y Combinator", "Endeavor Argentina"],
        "traccion": "sin cifra con fuente primaria en este corte",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Incutex la presenta como startup cordobesa seleccionada por Y Combinator.",
        "nivel_evidencia": "declarado",
        "fuentes": ["https://www.incutex.com.ar/blog/la-startup-cordobesa-filadd-fue-seleccionada-por-y-combinator"],
        "en_atlas_antes": True,
    },
    {
        "empresa": "ONE",
        "descripcion": "Checkout global con liquidación en USDT.",
        "anio_fundacion": 2022,
        "fundadores": ["Atilio Cerban", "Alejandro Pasccon"],
        "sector": "Fintech",
        "rondas": [
            {"ronda": "Seed", "fecha": "2025-09", "monto": "US$ 1,2 M", "lideres": "Alaya Capital", "inversores": "Draper Cygnus, Sancor Seguros Ventures, BYMA", "fuente": "https://www.iproup.com/finanzas/60430-one-paypal-argentina-cobro-rapido-global-economico-startup-usdt", "nivel": "verificado"}
        ],
        "inversores": ["Alaya Capital", "Draper Cygnus", "Sancor Seguros Ventures", "BYMA"],
        "traccion": "iProUP, 28/9/2025: clientes en Argentina, Brasil, Colombia, España, Inglaterra, Perú y Uruguay, sin nombrarlos. Meta declarada: US$ 30 M de volumen en 2027.",
        "estado": "activa",
        "vinculo_cordoba": "fundadores",
        "vinculo_detalle": "Cerban fue CEO de Mobbex, con sede en Córdoba según su perfil público. iProUP no fija la sede de ONE en una ciudad.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.iproup.com/finanzas/60430-one-paypal-argentina-cobro-rapido-global-economico-startup-usdt",
            "https://www.forbesargentina.com/negocios/esta-fintech-argentina-anuncia-una-ronda-us-12-millones-acelera-su-plan-simplificar-pagos-internacionales-n79541",
        ],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Ualabee",
        "descripcion": "Datos de transporte público y movilidad urbana.",
        "anio_fundacion": 2017,
        "fundadores": ["Joaquín Di Mario", "Alexis Picón"],
        "sector": "Movilidad",
        "rondas": [
            {"ronda": "Pre-seed municipal", "fecha": "2022-09", "monto": "US$ 117.288", "lideres": "Municipalidad de Córdoba y BID Lab", "inversores": "Municipalidad de Córdoba, BID Lab", "fuente": "https://inversorlatam.com/ualabee-recibira-una-inversion-de-usd-117-288/", "nivel": "verificado"}
        ],
        "inversores": ["Municipalidad de Córdoba", "BID Lab"],
        "traccion": "Forbes Argentina, 18/8/2021: 15 personas además de los socios, y facturación esperada de US$ 350.000 en 2021. Es una proyección de esa nota.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Forbes y la UTN FRC ubican el origen en Córdoba. Ya figuraba en coinvertidas; no tenía ficha de ronda.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.forbesargentina.com/negocios/de-cordoba-latam-crearon-waze-transporte-publico-crecen-region-n7455",
            "https://inversorlatam.com/ualabee-recibira-una-inversion-de-usd-117-288/",
        ],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Quantex",
        "descripcion": "Liquidez y renta fija en el mercado OTC.",
        "anio_fundacion": None,
        "fundadores": ["Marco Dibo"],
        "sector": "Fintech",
        "rondas": [
            {"ronda": "Seed", "fecha": "2022-05", "monto": "US$ 0,5 M", "lideres": "BYMA", "inversores": "BYMA", "fuente": "https://www.cronista.com/finanzas-mercados/startup-cordobesa-recibio-una-inversion-de-us-500000-y-un-apoyo-clave-de-un-actor-del-mercado/", "nivel": "verificado"}
        ],
        "inversores": ["BYMA"],
        "traccion": "sin cifra operativa con fuente en este corte",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "El Cronista la llama startup cordobesa.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.cronista.com/finanzas-mercados/startup-cordobesa-recibio-una-inversion-de-us-500000-y-un-apoyo-clave-de-un-actor-del-mercado/",
            "https://www.byma.com.ar/newsroom/byma-invirti-en-la-fintech-quantex",
        ],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Yerbo",
        "descripcion": "Herramientas de bienestar y prevención de burnout para equipos de tecnología.",
        "anio_fundacion": 2019,
        "fundadores": ["Marcos Spontón"],
        "sector": "Healthtech",
        "rondas": [
            {"ronda": "Pre-seed", "fecha": "2021-11", "monto": "US$ 455.000", "lideres": "Newtopia Ventures", "inversores": "Newtopia Ventures, ángeles", "fuente": "https://forbes.co/2021/11/29/emprendedores/yerbo-propone-atender-la-salud-mental-de-los-equipos-de-tecnologia-arranca-con-inversion-de-us455-000", "nivel": "verificado"}
        ],
        "inversores": ["Newtopia Ventures"],
        "traccion": "iProUP, 3/9/2020: 155 mil testeos en Burnoutindex. Es una cifra de ese año.",
        "estado": "cerrada",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "iProUP la presenta como app cordobesa. El cierre de operaciones se anunció en 2024.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.iproup.com/innovacion/16476-ee-uu-furor-por-una-app-que-busca-prevenir-el-burnout",
            "https://forbes.co/2021/11/29/emprendedores/yerbo-propone-atender-la-salud-mental-de-los-equipos-de-tecnologia-arranca-con-inversion-de-us455-000",
        ],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Siembro",
        "descripcion": "Financiamiento agro en el punto de venta.",
        "anio_fundacion": 2017,
        "fundadores": ["Nicolás Simonassi"],
        "sector": "Agfintech",
        "rondas": [
            {"ronda": "Seed", "fecha": "2021-06", "monto": "US$ 0,3 M", "lideres": "Kirchner Impact Foundation y Cacao Capital", "inversores": "Seedstars", "fuente": "https://kirchnerimpact.com/kirchner-impact-foundation-announces-investment-in-innovative-lending-platform/", "nivel": "verificado"}
        ],
        "inversores": ["Kirchner Impact Foundation", "Cacao Capital", "Seedstars"],
        "traccion": "Agencia Córdoba Innovar, 10/7/2023: más de US$ 30 M en créditos y más de 100 puntos de venta. Es una declaración recogida por la Agencia.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "El Cronista, 11/11/2018: Siembro nació en Río Cuarto.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.cronista.com/finanzas-mercados/una-fintech-ofrece-al-agro-financiar-materias-primas-con-pagare-bursatil/",
            "https://kirchnerimpact.com/kirchner-impact-foundation-announces-investment-in-innovative-lending-platform/",
        ],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Tiendoo",
        "descripcion": "Supermercado digital.",
        "anio_fundacion": None,
        "fundadores": ["Nicolás Arévalo", "Sebastián Gaviglio", "Gustavo Freytes"],
        "sector": "Comercio",
        "rondas": [
            {"ronda": "Seed", "fecha": "2021-07", "monto": "US$ 180.000 informados después, sin desglose", "lideres": "Incutex", "inversores": "Incutex, ángeles", "fuente": "https://www.incutex.com.ar/blog/tiendoo-la-nueva-startup-invertida-por-incutex-que-apuesta-al-consumo-masivo", "nivel": "declarado"}
        ],
        "inversores": ["Incutex"],
        "traccion": "sin cifra con fuente en este corte",
        "estado": "sin dato",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Figura en coinvertidas de la Agencia. El estado actual no tiene un cierre público confirmado en prensa abierta.",
        "nivel_evidencia": "declarado",
        "fuentes": ["https://www.incutex.com.ar/blog/tiendoo-la-nueva-startup-invertida-por-incutex-que-apuesta-al-consumo-masivo"],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Wombo Academy",
        "descripcion": "Formación en e-sports.",
        "anio_fundacion": None,
        "fundadores": ["Leandro Chiaria", "Gianni Oliva", "Fermín Bessolo"],
        "sector": "Edtech",
        "rondas": [
            {"ronda": "Cheque de aceleradora", "fecha": "2021-10", "monto": "US$ 60.000", "lideres": "500 Global", "inversores": "500 Global", "fuente": "https://www.forbesargentina.com/negocios/cuales-son-tres-empresas-argentinas-invertira-500-global-n9374", "nivel": "verificado"}
        ],
        "inversores": ["500 Global"],
        "traccion": "sin cifra con fuente en este corte",
        "estado": "sin dato",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "El relevamiento de Demo Days la ubica en Córdoba. Forbes confirma el cheque de 500 Global a una empresa argentina de ese nombre.",
        "nivel_evidencia": "verificado",
        "fuentes": ["https://www.forbesargentina.com/negocios/cuales-son-tres-empresas-argentinas-invertira-500-global-n9374"],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Qubik",
        "descripcion": "Logística 4PL y plataforma de operadores.",
        "anio_fundacion": None,
        "fundadores": ["Matías Jalil"],
        "sector": "Logística",
        "rondas": [
            {"ronda": "Fondo Córdoba Ciudad Inteligente", "fecha": "2024-10", "monto": "monto no publicado", "lideres": "Fondo CCI", "inversores": "Fondo CCI, BID Lab", "fuente": "https://fondocci.cordoba.gob.ar/la-municipalidad-de-cordoba-junto-a-bid-lab-anuncia-6-nuevas-startups-invertidas-por-el-fondo-cci/", "nivel": "verificado"}
        ],
        "inversores": ["Fondo Córdoba Ciudad Inteligente", "BID Lab"],
        "traccion": "Forbes Argentina, 17/2/2022, habla de facturación mensual. Esa cifra no se reutiliza acá porque el corte de esta ficha no la volvió a cotejar línea por línea.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Forbes la llama startup cordobesa. Ya estaba en coinvertidas.",
        "nivel_evidencia": "verificado",
        "fuentes": [
            "https://www.forbesargentina.com/negocios/como-qubik-startup-cordobesa-factura-10000000-mes-prepara-su-expansion-regional-n12847",
            "https://fondocci.cordoba.gob.ar/la-municipalidad-de-cordoba-junto-a-bid-lab-anuncia-6-nuevas-startups-invertidas-por-el-fondo-cci/",
        ],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Embryoxite",
        "descripcion": "Test no invasivo con IA para tratamientos de fertilización.",
        "anio_fundacion": None,
        "fundadores": [],
        "sector": "Biotech",
        "rondas": [
            {"ronda": "Pre-seed", "fecha": "2022-07", "monto": "US$ 200.000", "lideres": "GridX", "inversores": "GridX", "fuente": "https://www.puntal.com.ar/embryoxite/embryoxite-revoluciona-los-tratamientos-fertilidad-asistida-el-uso-la-inteligencia-artificial-n210195", "nivel": "declarado"}
        ],
        "inversores": ["GridX"],
        "traccion": "sin cifra clínica con fuente en este corte",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Puntal cubre el caso desde el sur de Córdoba. Ya estaba en coinvertidas.",
        "nivel_evidencia": "declarado",
        "fuentes": ["https://www.puntal.com.ar/embryoxite/embryoxite-revoluciona-los-tratamientos-fertilidad-asistida-el-uso-la-inteligencia-artificial-n210195"],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Tracestory",
        "descripcion": "Trazabilidad del origen de alimentos.",
        "anio_fundacion": None,
        "fundadores": [],
        "sector": "Agtech",
        "rondas": [
            {"ronda": "Pre-seed", "fecha": "sin fecha inequívoca en la nota", "monto": "US$ 300.000", "lideres": "Xperiment", "inversores": "Xperiment", "fuente": "https://www.perfil.com/noticias/cordoba/tracestory-logra-ser-invertido-por-el-fondo-de-agtech-mas-importante-del-pais-us-300-mil-en-ronda-pre-semilla.phtml", "nivel": "declarado"}
        ],
        "inversores": ["Xperiment"],
        "traccion": "sin cifra con fuente en este corte",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Perfil Córdoba cubre el caso. Ya estaba en coinvertidas. La fecha de la nota pide una segunda lectura.",
        "nivel_evidencia": "declarado",
        "fuentes": ["https://www.perfil.com/noticias/cordoba/tracestory-logra-ser-invertido-por-el-fondo-de-agtech-mas-importante-del-pais-us-300-mil-en-ronda-pre-semilla.phtml"],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Aivo",
        "descripcion": "Chatbots y atención automatizada.",
        "anio_fundacion": None,
        "fundadores": [],
        "sector": "SaaS",
        "rondas": [],
        "inversores": [],
        "traccion": "Adquirida por Engageware en 2023. El monto no fue divulgado.",
        "estado": "adquirida",
        "vinculo_cordoba": "fundadores",
        "vinculo_detalle": "Mundo Empresas, 28/8/2023: el emprendedor es de Leones, Córdoba.",
        "nivel_evidencia": "verificado",
        "fuentes": ["https://mundoempresas.com.ar/la-empresa-de-un-emprendedor-de-leones-fue-adquirida-por-una-de-estados-unidos/"],
        "en_atlas_antes": False,
    },
    {
        "empresa": "Exomindset",
        "descripcion": "Desarrollo de software, datos e inteligencia artificial.",
        "anio_fundacion": 2019,
        "fundadores": ["Eduardo Coll", "Leonardo Milocco"],
        "sector": "Software",
        "rondas": [],
        "inversores": [],
        "traccion": "La Voz, 19/12/2026: más de 40 clientes y 95 colaboradores.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Sede en La Calera, Córdoba.",
        "nivel_evidencia": "verificado",
        "fuentes": ["https://www.lavoz.com.ar/negocios/primera-tecnologica-calera-quiere-llevar-robots-fabricas-desarrolla-propio-vehiculo-autonomo_0_rTafZEnWKA.html"],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Wilab",
        "descripcion": "Ingeniería de datos para redes de telecomunicaciones y agentes sobre datos de la empresa.",
        "anio_fundacion": 2018,
        "fundadores": ["Tomás Achával", "Javier Roberts", "Emeric Ureel"],
        "sector": "Telecom",
        "rondas": [],
        "inversores": [],
        "traccion": "LA NACION, 10/2/2022: clientes en Estados Unidos, Uruguay, Paraguay y Filipinas, y arranque en Noruega.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "LA NACION la presenta como startup cordobesa.",
        "nivel_evidencia": "verificado",
        "fuentes": ["https://www.lanacion.com.ar/economia/comercio-exterior/una-startup-cordobesa-busca-simplificar-la-industria-nid10022022/"],
        "en_atlas_antes": True,
    },
    {
        "empresa": "Kenility",
        "descripcion": "Desarrollo de software para otras empresas.",
        "anio_fundacion": 2019,
        "fundadores": ["Pablo Abbate", "Vanesa Teruel"],
        "sector": "Software",
        "rondas": [],
        "inversores": [],
        "traccion": "Punto a Punto, 12/11/2021: de 13 colaboradores en 2019 a 28 en 2020, con proyección de 100. La proyección no se toma como dato cerrado.",
        "estado": "activa",
        "vinculo_cordoba": "sede",
        "vinculo_detalle": "Punto a Punto: fundada en Córdoba en 2019.",
        "nivel_evidencia": "verificado",
        "fuentes": ["https://puntoapunto.com.ar/https-puntoapunto-com-ar-kenility-proyecta-llegar-a-100-empleados-y-poner-un-pie-en-eeuu"],
        "en_atlas_antes": True,
    },
]

VALIDACION = [
    {"empresa": "clicOH", "campo": "inversores Serie A", "antes": "Tiger Global, Carao Ventures", "despues": "Tiger Global, JAM Fund, Flexport, FundersClub, Vast VC", "cambio": True, "fuente": "https://www.bloomberglinea.com/2022/05/23/startup-cordobesa-clicoh-cierra-ronda-por-us25-millones-y-apunta-a-colombia/", "fecha_fuente": "2022-05-23", "nivel": "verificado"},
    {"empresa": "clicOH", "campo": "monto Serie A", "antes": "US$ 25 M", "despues": "US$ 25 M", "cambio": False, "fuente": "https://www.bloomberglinea.com/2022/05/23/startup-cordobesa-clicoh-cierra-ronda-por-us25-millones-y-apunta-a-colombia/", "fecha_fuente": "2022-05-23", "nivel": "verificado"},
    {"empresa": "Wibond", "campo": "monto seed", "antes": "US$ 6,0 M en la ronda; US$ 6,05 M en la ficha de empresa", "despues": "US$ 6 M", "cambio": True, "fuente": "https://eleconomista.com.ar/negocios/wibond-cerro-ronda-inversiones-us-6-millones-n54429", "fecha_fuente": "2022-06-30", "nivel": "verificado"},
    {"empresa": "Wise CX", "campo": "monto 2025", "antes": "US$ 16 M como ronda", "despues": "monto de la reinversión no publicado; US$ 16 M es ARR de 2024", "cambio": True, "fuente": "https://www.telefonica.com/es/sala-comunicacion/prensa/wayra-refuerza-apuesta-wise-cx-impulsar-crecimiento-brasil-espana/", "fecha_fuente": "2025-02-13", "nivel": "verificado"},
    {"empresa": "Satellites on Fire", "campo": "sede", "antes": "Córdoba", "despues": "Buenos Aires; origen temático en incendios de Córdoba", "cambio": True, "fuente": "https://www.lanacion.com.ar/economia/campo/tiene-22-anos-y-es-ceo-creo-un-sistema-que-detecta-incendios-forestales-antes-que-la-nasa-y-levanto-nid07042026/", "fecha_fuente": "2026-04-07", "nivel": "verificado"},
    {"empresa": "Satellites on Fire", "campo": "monto seed", "antes": "US$ 2,7 M", "despues": "US$ 2,7 M", "cambio": False, "fuente": "https://latamlist.com/satellites-on-fire-raises-2-7m/", "fecha_fuente": "2026-04", "nivel": "verificado"},
    {"empresa": "Splight", "campo": "sede", "antes": "Córdoba", "despues": "San Francisco; fundador cordobés", "cambio": True, "fuente": "https://www.prnewswire.com/news-releases/splight-raises-12-4m-to-expand-transmission-capacity-with-machine-learning-amid-surging-demand-from-data-centers-and-utilities-302538185.html", "fecha_fuente": "2025-08-26", "nivel": "verificado"},
    {"empresa": "Splight", "campo": "capital acumulado", "antes": "US$ 26,5 M", "despues": "US$ 26,5 M", "cambio": False, "fuente": "https://www.forbesargentina.com/negocios/renuncio-su-trabajo-argentina-mudo-silicon-valley-levanto-us-265-millones-su-startup-energia-n91291", "fecha_fuente": "2026-05", "nivel": "verificado"},
    {"empresa": "Avedian", "campo": "etapa", "antes": "semilla", "despues": "ronda 2025, sin etiqueta de semilla en la fuente", "cambio": True, "fuente": "https://www.latamrepublic.com/avedian-raises-usd-2-2m-led-by-meet-capital-to-accelerate-its-global-healthtech-expansion/", "fecha_fuente": "2025-11-17", "nivel": "verificado"},
    {"empresa": "Avedian", "campo": "monto", "antes": "US$ 2,2 M", "despues": "US$ 2,2 M", "cambio": False, "fuente": "https://www.iproup.com/economia-digital/61818-argentinos-usan-ia-y-big-data-para-revolucionar-la-salud", "fecha_fuente": "2025-11-15", "nivel": "verificado"},
    {"empresa": "Kilimo", "campo": "monto Serie A", "antes": "US$ 7,5 M", "despues": "US$ 7,5 M", "cambio": False, "fuente": "https://www.lavoz.com.ar/negocios/la-cordobesa-kilimo-sigue-levantando-capital-recaudo-us-75-millones-en-una-nueva-ronda-de-inversion/", "fecha_fuente": "2024-07-10", "nivel": "verificado"},
    {"empresa": "Anyone AI", "campo": "monto pre-seed", "antes": "US$ 1,5 M", "despues": "US$ 1,5 M", "cambio": False, "fuente": "https://latamlist.com/anyone-ai-secures-1-5-million-pre-seed-round/", "fecha_fuente": "2022-06-28", "nivel": "verificado"},
    {"empresa": "Nippy", "campo": "monto pre-seed", "antes": "US$ 1 M", "despues": "US$ 1 M", "cambio": False, "fuente": "https://techla.pro/2023/01/30/nippy-levanta-su-ronda-pre-seed-para-ayudar-a-trabajadores-independientes/", "fecha_fuente": "2023-01-30", "nivel": "verificado"},
    {"empresa": "ONE", "campo": "monto", "antes": "sin monto público", "despues": "US$ 1,2 M seed, 2025", "cambio": True, "fuente": "https://www.iproup.com/finanzas/60430-one-paypal-argentina-cobro-rapido-global-economico-startup-usdt", "fecha_fuente": "2025-09-28", "nivel": "verificado"},
    {"empresa": "Sytex", "campo": "monto", "antes": "US$ 0,5 M declarado", "despues": "US$ 0,5 M, sigue en declarado", "cambio": False, "fuente": "https://seedtable.com/companies/sytex", "fecha_fuente": "sin fecha de comunicado", "nivel": "declarado"},
    {"empresa": "Filadd", "campo": "monto", "antes": "US$ 0,325 M declarado", "despues": "US$ 0,325 M, sigue en declarado", "cambio": False, "fuente": "https://seedtable.com/companies/filadd", "fecha_fuente": "sin fecha de comunicado", "nivel": "declarado"},
    {"empresa": "Eduardo Coll", "campo": "formación", "antes": "Ingeniero en Sistemas, UNC", "despues": "Ingeniero en Sistemas, UTN; MBA, UNC", "cambio": True, "fuente": "https://www.lavoz.com.ar/negocios/primera-tecnologica-calera-quiere-llevar-robots-fabricas-desarrolla-propio-vehiculo-autonomo_0_rTafZEnWKA.html", "fecha_fuente": "2026-12-19", "nivel": "verificado"},
]

FALTANTES_CANDIDATAS = [
    {"empresa": "Cucuru", "motivo": "Hay vínculo de un cofundador con Córdoba y una ficha de base de datos con US$ 150 mil. No hay comunicado de prensa que cierre el monto.", "fuente": "https://cordoba-inversiones.vercel.app/capital"},
    {"empresa": "SiloReal", "motivo": "Ronda pública de US$ 2,5 M en 2026. La sede publicada es Beccar, Buenos Aires.", "fuente": "https://www.iproup.com/startups/66489-billetera-argentina-para-el-campo-levanta-us25-millones-usa-granos-para-prestamos"},
    {"empresa": "Teramot", "motivo": "Seed pública de US$ 1,1 M. La compañía es de Rosario.", "fuente": "https://www.forbesargentina.com/innovacion/fisicos-argentinos-balseiro-cierran-una-ronda-us-21-millones-acelerar-adopcion-ia-empresas-n80407"},
    {"empresa": "DeepAgro", "motivo": "Seed pública de US$ 2 M. La sede es Casilda, Santa Fe.", "fuente": "https://www.lanacion.com.ar/economia/campo/una-empresa-de-inteligencia-artificial-para-el-agro-obtuvo-us2-millones-y-pondra-un-pie-en-brasil-nid08122023/"},
    {"empresa": "SIMA", "motivo": "Ronda pública de US$ 2 M. La sede es Rosario.", "fuente": "https://www.forbesargentina.com/negocios/la-argentina-sima-agtech-levanto-us-2-millones-crece-region-n18363"},
    {"empresa": "Alquila Tu Cancha", "motivo": "Empezó a operar en Córdoba. Las notas posteriores ubican a los fundadores y la operación principal fuera de una sede cordobesa confirmada.", "fuente": "https://www.somospymes.com.ar/casos-exito/crearon-una-app-hacer-mas-facil-alquilar-una-cancha-y-tienen-mas-250-mil-usuarios-n5390925"},
    {"empresa": "Master Me Up", "motivo": "Hay pre-seed anunciada, sin monto publicado y sin sede cordobesa confirmada en esta pasada.", "fuente": "https://mastermeup.com/revision-anual-2021/"},
    {"empresa": "Uiflou", "motivo": "Hay ronda pública con La Segunda. El monto de US$ 250.000 aparece en una cobertura y no en el anuncio de octubre de 2025.", "fuente": "https://thestandardcio.com/2025/10/15/la-segunda-seguros-invierte-en-uiflou-de-ia-para-prevencion-de-riesgos-laborales/"},
    {"empresa": "SkyBlue Analytics", "motivo": "Ronda estratégica con monto no publicado. El vínculo con Córdoba no quedó fijado en esta pasada.", "fuente": "https://www.prnewswire.com/news-releases/skyblue-analytics-announces-strategic-investment-round-to-expand-global-coverage-302641912.html"},
    {"empresa": "Mobbex", "motivo": "Fintech cordobesa visible. El tracker solo consigna un grant. La adquisición por Ualá aparece en un perfil público y no se tomó como exit verificado en prensa.", "fuente": "https://www.bloomberglinea.com/2022/09/02/boom-del-ecosistema-startup-cordobes-estas-son-las-empresas-con-potencial-de-unicornio/"},
    {"empresa": "Belo", "motivo": "Serie A de US$ 14 M ya está en En Córdoba por equipo. La casa matriz publicada es Buenos Aires.", "fuente": "https://latamlist.com/belo-raises-14m-series-a-led-by-tether/"},
    {"empresa": "Full Audits", "motivo": "Inversión del Fondo CCI sin monto publicado. Ya está en coinvertidas.", "fuente": "https://fondocci.cordoba.gob.ar/la-municipalidad-de-cordoba-junto-a-bid-lab-anuncia-6-nuevas-startups-invertidas-por-el-fondo-cci/"},
]

UNIVERSIDADES = [
    {"fundador": "Jairo Trad", "empresa": "Kilimo", "universidad": "Universidad Nacional de Córdoba", "grupo": "cordoba", "detalle": "Ingeniero en Computación", "fuente": "https://kilimo.com/nosotros/", "fecha_fuente": "sin fecha en la página", "nivel": "declarado"},
    {"fundador": "Guillermo Tabares", "empresa": "Avedian", "universidad": "Universidad Nacional de Córdoba", "grupo": "cordoba", "detalle": "Médico cirujano", "fuente": "https://www.iproup.com/economia-digital/61818-argentinos-usan-ia-y-big-data-para-revolucionar-la-salud", "fecha_fuente": "2025-11-15", "nivel": "verificado"},
    {"fundador": "Pablo Tabares", "empresa": "Avedian", "universidad": "Universidad Nacional de Córdoba", "grupo": "cordoba", "detalle": "Abogado; la nota dice que los tres hermanos se graduaron en la UNC", "fuente": "https://www.iproup.com/economia-digital/61818-argentinos-usan-ia-y-big-data-para-revolucionar-la-salud", "fecha_fuente": "2025-11-15", "nivel": "verificado"},
    {"fundador": "Facundo Tabares", "empresa": "Avedian", "universidad": "Universidad Nacional de Córdoba", "grupo": "cordoba", "detalle": "Contador; la nota dice que los tres hermanos se graduaron en la UNC", "fuente": "https://www.iproup.com/economia-digital/61818-argentinos-usan-ia-y-big-data-para-revolucionar-la-salud", "fecha_fuente": "2025-11-15", "nivel": "verificado"},
    {"fundador": "Agustín Caverzasi", "empresa": "Anyone AI", "universidad": "Universidad Nacional de Córdoba", "grupo": "cordoba", "detalle": "Tesis de ingeniería en computación", "fuente": "https://yespress.io/agustin-caverzasi", "fecha_fuente": "2026-12-16", "nivel": "verificado"},
    {"fundador": "Thomas Vadora", "empresa": "Splight", "universidad": "Universidad Nacional de Córdoba", "grupo": "cordoba", "detalle": "Licenciatura y maestría en Ciencias de la Computación, FAMAF", "fuente": "https://famaf.unc.edu.ar/la-facultad/institucional/secretar%C3%ADas/prosecretar%C3%ADa-de-comunicaci%C3%B3n-y-divulgaci%C3%B3n-cient%C3%ADfica/thomas-vadora-ofreciendo-soluciones-a-empresas-de-energ%C3%ADas-renovables-utilizando-inteligencia-artificial/", "fecha_fuente": "2023-09-11", "nivel": "verificado"},
    {"fundador": "Eduardo Coll", "empresa": "Exomindset", "universidad": "Universidad Nacional de Córdoba", "grupo": "cordoba", "detalle": "MBA", "fuente": "https://www.lavoz.com.ar/negocios/primera-tecnologica-calera-quiere-llevar-robots-fabricas-desarrolla-propio-vehiculo-autonomo_0_rTafZEnWKA.html", "fecha_fuente": "2026-12-19", "nivel": "verificado"},
    {"fundador": "Leonardo Milocco", "empresa": "Exomindset", "universidad": "Universidad Nacional de Córdoba", "grupo": "cordoba", "detalle": "Licenciado en Administración de Empresas", "fuente": "https://www.lavoz.com.ar/negocios/primera-tecnologica-calera-quiere-llevar-robots-fabricas-desarrolla-propio-vehiculo-autonomo_0_rTafZEnWKA.html", "fecha_fuente": "2026-12-19", "nivel": "verificado"},
    {"fundador": "Ezequiel Bucai", "empresa": "Wibond", "universidad": "Universidad Católica de Córdoba", "grupo": "cordoba", "detalle": "Licenciado en Administración y contador público", "fuente": "https://www.crunchbase.com/person/ezequiel-bucai", "fecha_fuente": "perfil público consultado en diciembre de 2026", "nivel": "declarado"},
    {"fundador": "Tomás Achával", "empresa": "Wilab", "universidad": "Universidad Católica de Córdoba", "grupo": "cordoba", "detalle": "Ingeniero electrónico. LA NACION confirma el título y no nombra la universidad; The Org nombra la UCC.", "fuente": "https://theorg.com/org/wilab/org-chart/tomas-achaval", "fecha_fuente": "perfil público", "nivel": "declarado"},
    {"fundador": "Marcos Spontón", "empresa": "Yerbo", "universidad": "Universidad Católica de Córdoba", "grupo": "cordoba", "detalle": "Crunchbase dice que asistió a la UCC. CorLab lo presenta como licenciado en Ciencia Política y no nombra la universidad.", "fuente": "https://www.crunchbase.com/person/marcos-sponton", "fecha_fuente": "perfil público", "nivel": "declarado"},
    {"fundador": "Joaquín Di Mario", "empresa": "Ualabee", "universidad": "UTN Facultad Regional Córdoba", "grupo": "cordoba", "detalle": "Ingeniería en Sistemas. CorLab dice UTN de Córdoba; el Departamento de Sistemas de la FRC reproduce la nota.", "fuente": "https://corlab.cordoba.gob.ar/actividad/nuevo-capitulo-de-experiencias-emprendedoras-okrs-y-movilidad-inteligente/", "fecha_fuente": "2020-09-05", "nivel": "verificado"},
    {"fundador": "Pablo Abbate", "empresa": "Kenility", "universidad": "UTN Facultad Regional Córdoba", "grupo": "cordoba", "detalle": "El propio fundador llama alma mater a la UTN Facultad Regional Córdoba en una publicación pública.", "fuente": "https://www.linkedin.com/posts/psabbate_thrilled-to-be-back-at-my-alma-mater-utn-activity-7240432725520732160-eIWZ", "fecha_fuente": "2024-09-13", "nivel": "declarado"},
    {"fundador": "Pablo Abbate", "empresa": "Kenility", "universidad": "Universidad Siglo 21", "grupo": "cordoba", "detalle": "MBA", "fuente": "https://www.linkedin.com/in/psabbate", "fecha_fuente": "perfil público", "nivel": "declarado"},
    {"fundador": "David Cabrera", "empresa": "Wise CX", "universidad": "UTN Facultad Regional Villa María", "grupo": "cordoba", "detalle": "Ingeniería en Sistemas", "fuente": "https://www.lavoz.com.ar/negocios/varillas-mundo-historia-cordobeses-conquistaron-espana-ia-ahora-buscan-us-20-millones_0_7gYfAhXWcJ.html", "fecha_fuente": "2026-07-04", "nivel": "verificado"},
    {"fundador": "Eduardo Coll", "empresa": "Exomindset", "universidad": "UTN, regional no indicada en La Voz", "grupo": "sin_regional", "detalle": "Ingeniero en Sistemas. La Voz nombra la UTN y no la regional. No se atribuye a la FRC.", "fuente": "https://www.lavoz.com.ar/negocios/primera-tecnologica-calera-quiere-llevar-robots-fabricas-desarrolla-propio-vehiculo-autonomo_0_rTafZEnWKA.html", "fecha_fuente": "2026-12-19", "nivel": "verificado"},
    {"fundador": "Franco Scapin", "empresa": "Rocbird", "universidad": "UTN, regional no indicada", "grupo": "sin_regional", "detalle": "Ingeniero en Sistemas. El perfil público nombra la UTN y no la regional.", "fuente": "https://www.zoominfo.com/p/Franco-Scapin/8556841712", "fecha_fuente": "perfil público", "nivel": "declarado"},
    {"fundador": "Atilio Cerban", "empresa": "ONE", "universidad": "Colegio Universitario IES", "grupo": "cordoba", "detalle": "Diseño gráfico, estudios no terminados. El sitio de IES usa también el nombre IES Siglo 21. No se cuenta como título de la Universidad Siglo 21.", "fuente": "https://www.linkedin.com/in/atiliocerban", "fecha_fuente": "perfil público", "nivel": "declarado"},
    {"fundador": "Thomas Vadora", "empresa": "Splight", "universidad": "University of Toronto", "grupo": "fuera", "detalle": "Especialización en inteligencia artificial", "fuente": "https://www.lanacion.com.ar/tecnologia/energia-artificial-es-argentino-tiene-24-anos-y-creo-una-empresa-que-recauda-millones-nid12092023/", "fecha_fuente": "2023-09-12", "nivel": "verificado"},
    {"fundador": "Carlos Caldart", "empresa": "Splight", "universidad": "Instituto Balseiro", "grupo": "fuera", "detalle": "Magíster en Física. El Balseiro está en Bariloche.", "fuente": "https://www.iproup.com/startups/49227-argentinos-desarrollan-inteligencia-artificial-para-mejorar-red-electrica", "fecha_fuente": "2024-08-10", "nivel": "verificado"},
    {"fundador": "Carlos Caldart", "empresa": "Splight", "universidad": "Universidad Nacional de Quilmes", "grupo": "fuera", "detalle": "Doctorado en Ciencia y Tecnología", "fuente": "https://www.iproup.com/startups/49227-argentinos-desarrollan-inteligencia-artificial-para-mejorar-red-electrica", "fecha_fuente": "2024-08-10", "nivel": "verificado"},
    {"fundador": "Carlos Caldart", "empresa": "Splight", "universidad": "Universidad de Mendoza", "grupo": "fuera", "detalle": "Ingeniería biomédica", "fuente": "http://depts.washington.edu/delaiglesialab/wordpress/carlos-caldart/", "fecha_fuente": "página del laboratorio", "nivel": "declarado"},
    {"fundador": "Diego Amondaray", "empresa": "Nippy", "universidad": "Universidad de Buenos Aires", "grupo": "fuera", "detalle": "Abogado", "fuente": "https://www.cronista.com/infotechnology/entreprenerds/es-abogado-creo-una-plataforma-de-beneficios-para-trabajadores-de-apps-y-busca-us-10-m-para-crecer/", "fecha_fuente": "2022-05-09", "nivel": "verificado"},
    {"fundador": "Pablo Cavallo", "empresa": "Wise CX", "universidad": "UTN, perfil público indica Regional Avellaneda", "grupo": "fuera", "detalle": "Ingeniería en Sistemas. No se atribuye a una regional de Córdoba.", "fuente": "https://www.linkedin.com/in/pablocavallo", "fecha_fuente": "perfil público", "nivel": "declarado"},
    {"fundador": "Guillermo Tabares", "empresa": "Avedian", "universidad": "Babson College", "grupo": "fuera", "detalle": "Estudios de negocios", "fuente": "https://avedian.tech/team/guillermo-tabaras/", "fecha_fuente": "2023-03-25", "nivel": "declarado"},
]


def founder_universe():
    fun = json.loads((ROOT / "site/fundadores.json").read_text(encoding="utf-8"))
    names = set()
    for row in fun.get("rows", []):
        raw = row.get("f") or ""
        raw = raw.replace(" y ", ";").replace(",", ";")
        for part in raw.split(";"):
            part = part.strip()
            if part and part.lower() not in {"un socio", "dos socios", "tres socios"}:
                names.add(part)
    for p in fun.get("perfiles", []):
        if p.get("n"):
            names.add(p["n"])
    for f in FICHAS:
        for n in f.get("fundadores") or []:
            names.add(n)
    # drop incomplete labels
    clean = []
    for n in sorted(names):
        if re.search(r"socio", n, re.I):
            continue
        clean.append(n)
    return clean


def main():
    dump("site/fichas.json", {
        "corte": "2026-12-30",
        "n": len(FICHAS),
        "n_nuevas": sum(1 for f in FICHAS if not f["en_atlas_antes"]),
        "nota": "Fichas de empresas con ronda, exit o protagonismo en el Atlas, más las que se suman en este corte. Cada fila lleva fuente. Lo que no tiene fuente queda dicho.",
        "fichas": FICHAS,
    })
    cambios = [v for v in VALIDACION if v["cambio"]]
    dump("site/validacion.json", {
        "corte": "2026-12-30",
        "n_filas": len(VALIDACION),
        "n_empresas": len({v["empresa"] for v in VALIDACION}),
        "n_correcciones": len(cambios),
        "filas": VALIDACION,
    })
    dump("site/faltantes.json", {
        "corte": "2026-12-30",
        "agregadas": [f["empresa"] for f in FICHAS if not f["en_atlas_antes"]],
        "candidatas": FALTANTES_CANDIDATAS,
        "nota": "Las agregadas tienen ficha y fuente. Las candidatas quedan aparte porque falta sede, monto o una fuente primaria.",
    })

    universo = founder_universe()
    documentados = sorted({u["fundador"] for u in UNIVERSIDADES})
    sin_doc = [n for n in universo if n not in documentados]
    por = defaultdict(set)
    for u in UNIVERSIDADES:
        por[u["universidad"]].add(u["fundador"])
    conteos = [{"universidad": k, "n": len(v), "fundadores": sorted(v), "grupo": next(x["grupo"] for x in UNIVERSIDADES if x["universidad"] == k)} for k, v in sorted(por.items(), key=lambda kv: (-len(kv[1]), kv[0]))]

    sem = json.loads((ROOT / "site/semillero.json").read_text(encoding="utf-8"))
    sem["universidades"] = {
        "piso": True,
        "n_universo": len(universo),
        "n_con_universidad": len(documentados),
        "n_sin_documentar": len(sin_doc),
        "n_vinculos": len(UNIVERSIDADES),
        "conteos": conteos,
        "vinculos": UNIVERSIDADES,
        "sin_documentar": sin_doc,
        "sin_casos": ["Universidad Blas Pascal", "IUA / UNDEF"],
        "nota": "Cada vínculo tiene una fuente pública propia. Un archivo interno se usó solo como pista y no se publica. Y Combinator, Digital House, Founder Institute y otros cursos no entran como universidad. UTN sin regional no se atribuye a la FRC. Es un piso.",
    }
    dump("site/semillero.json", sem)
    print("fichas", len(FICHAS), "nuevas", sum(1 for f in FICHAS if not f["en_atlas_antes"]))
    print("validacion", len(VALIDACION), "correcciones", len(cambios))
    print("universo", len(universo), "con universidad", len(documentados), "sin documentar", len(sin_doc))


if __name__ == "__main__":
    main()
