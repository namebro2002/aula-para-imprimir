"""La fábrica.
  python fabrica.py diario           elige, crea, comprueba y publica las fichas del día
  python fabrica.py validar          revisa temas.json antes de guardar temas nuevos
  python fabrica.py vista salida.html   arma una vista previa en un solo archivo
"""
import sys, json, shutil, datetime as d
from pathlib import Path
import generadores as G, verificador as V, paginas as P

R = Path(__file__).parent
leer = lambda f, x: json.loads((R / f).read_text("utf-8")) if (R / f).exists() else x
CFG = leer("config.json", {})
SECC = {"sopa-de-letras": leer("temas.json", []), "matematica": [dict(m, grupo=f"grado-{m['grado']}") for m in G.MATE]}
SITIO = R / "sitio"
_memo = {}


def armar(sec, o):
    k = (sec, o["slug"])
    if k not in _memo:
        _memo[k] = [G.sopa(o, n) for n in range(3)] if sec == "sopa-de-letras" else [G.hoja(o, v) for v in range(3)]
    return _memo[k]


def comprobar(sec, o):
    try:
        f = V.revisar_sopa if sec == "sopa-de-letras" else V.revisar_hoja
        return [e for x in armar(sec, o) for e in f(x)]
    except Exception as ex:
        return [str(ex)]


def elegir(sec, est, vis, hoy):
    """Primero lo de temporada; después, lo parecido a lo que ya trae visitas; después, el orden de la lista."""
    hechas = est["publicadas"]; pend = [o for o in SECC[sec] if f"{sec}/{o['slug']}" not in hechas and f"{sec}/{o['slug']}" not in est["rechazadas"]]
    def puntos(o):
        g = [vis.get(x["slug"], 0) for x in SECC[sec] if x["grupo"] == o["grupo"] and f"{sec}/{x['slug']}" in hechas]
        return (hoy.month in o.get("meses", []), sum(g) / len(g) if g else 0, not o.get("meses"))
    return sorted(pend, key=puntos, reverse=True)


def publicadas(sec, est): return [o for o in SECC[sec] if f"{sec}/{o['slug']}" in est["publicadas"]]


def hermanas(sec, o, est):
    x = [q for q in publicadas(sec, est) if q["slug"] != o["slug"]]
    return sorted(x, key=lambda q: q["grupo"] != o["grupo"])[:6]


def construir(est):
    import pdf
    if SITIO.exists(): shutil.rmtree(SITIO)
    url = CFG["dominio"].rstrip("/"); host = url.split("//")[1]; mapa = [(url + "/", max(est["publicadas"].values()))]
    for sec in SECC:
        enlace = lambda o, sec=sec: f"/{sec}/{o['slug']}/"
        for o in publicadas(sec, est):
            c = SITIO / sec / o["slug"]; c.mkdir(parents=True); x = armar(sec, o); h = hermanas(sec, o, est); canon = url + enlace(o)
            if sec == "sopa-de-letras":
                cu, ti = P.pag_sopa(o, x, h, enlace), f"Sopa de letras: {o['nombre']} para imprimir"
                de = f"Sopas de letras de {o['nombre'].lower()} en PDF: tres niveles, listas para imprimir y con respuestas."
                pdf.sopa(c / f"{o['slug']}.pdf", f"Sopa de letras: {o['nombre']}", x, host)
            else:
                cu, ti = P.pag_mate(o, x, h, enlace), f"{o['nombre']} para imprimir, {P.GRADO(o['grado'])}"
                de = f"{o['nombre']}: tres hojas de 20 ejercicios en PDF para {P.GRADO(o['grado'])}, con respuestas."
                pdf.mate(c / f"{o['slug']}.pdf", o, x, host)
            (c / "index.html").write_text(P.cascara(CFG, ti, de, cu, canon), "utf-8")
            mapa.append((canon, est["publicadas"][f"{sec}/{o['slug']}"]))
    dat = [[(o, armar(s, o)) for o in publicadas(s, est)] for s in SECC]; enl = lambda o: f"/{'matematica' if 'forma' in o else 'sopa-de-letras'}/{o['slug']}/"
    (SITIO / "index.html").write_text(P.cascara(CFG, f"{CFG['nombre']}: sopas de letras y hojas de matemática en PDF", "Sopas de letras y hojas de matemática gratis en PDF, con respuestas.", P.portada(CFG, *dat, enl), url + "/"), "utf-8")
    (SITIO / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{a}</loc><lastmod>{b}</lastmod></url>\n" for a, b in mapa) + "</urlset>\n")
    (SITIO / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {url}/sitemap.xml\n")
    return len(mapa)


def quedan(est): return sum(len(elegir(s, est, {}, d.date.today())) for s in SECC)


def diario(hoy, vis):
    est = leer("estado.json", {"publicadas": {}, "rechazadas": {}}); nuevas = []
    def una(sec):
        for o in elegir(sec, est, vis, hoy) if est["publicadas"] else [x for x in elegir(sec, est, vis, hoy)]:
            k = f"{sec}/{o['slug']}"; err = comprobar(sec, o)
            if err: est["rechazadas"][k] = err[:5]; continue
            est["publicadas"][k] = str(hoy); nuevas.append(k); return True
    if not est["publicadas"]:
        for sec, n in CFG["inicio"].items():
            for o in SECC[sec][:n]:
                k = f"{sec}/{o['slug']}"; err = comprobar(sec, o)
                if err: est["rechazadas"][k] = err[:5]
                else: est["publicadas"][k] = str(hoy); nuevas.append(k)
    else:
        secs = list(SECC)
        for i in range(CFG["por_dia"]):
            una(secs[i % 2]) or una(secs[(i + 1) % 2])
    total = construir(est); q = quedan(est)
    (R / "estado.json").write_text(json.dumps(est, ensure_ascii=False, indent=1), "utf-8")
    sem = [k for k, f in est["publicadas"].items() if (hoy - d.date.fromisoformat(f)).days < 7]
    top = sorted(vis.items(), key=lambda x: -x[1])[:5]
    inf = [f"# Resumen al {hoy:%d/%m/%Y}", "", f"- Páginas en la web: {total}", f"- Fichas nuevas en 7 días: {len(sem)}", f"- Visitas desde Google en 28 días: {sum(vis.values()) if vis else 'todavía sin datos'}",
           f"- Fichas en cola: {q}, alcanzan para {q // CFG['por_dia']} días", f"- Rechazadas por el control: {len(est['rechazadas'])}"]
    if top: inf += ["", "## Las más visitadas"] + [f"- {a}: {b}" for a, b in top]
    if q // CFG["por_dia"] < 10: inf += ["", "**Quedan pocos temas en cola.**"]
    (R / "resumen.md").write_text("\n".join(inf) + "\n", "utf-8")
    print(hoy, "nuevas:", nuevas, "| cola:", q)


def vista(sal):
    est = leer("estado.json", None); idd = lambda o: ("mate-" if "forma" in o else "sopa-") + o["slug"]; enl = lambda o: "#" + idd(o)
    dat = [[(o, armar(s, o)) for o in publicadas(s, est)] for s in SECC]
    v = f'<div data-v="inicio">{P.portada(CFG, *dat, enl)}</div>'
    for s, l in zip(SECC, dat):
        for o, x in l:
            v += f'<div data-v="{idd(o)}" hidden>{(P.pag_sopa if s == "sopa-de-letras" else P.pag_mate)(o, x, hermanas(s, o, est), enl, True)}</div>'
    js = P.JS + """
{const vs=[...document.querySelectorAll('[data-v]')];const ir=()=>{const h=location.hash.slice(1),v=vs.find(x=>x.dataset.v===h)||vs[0];vs.forEach(x=>x.hidden=x!==v);const a=v===vs[0]&&(h==='sopas'||h==='matematica')&&document.getElementById(h);a?a.scrollIntoView():scrollTo(0,0)};addEventListener('hashchange',ir);ir()}"""
    ex = '<meta name="claude:search" content="Sitio de fichas escolares para imprimir: sopas de letras por tema y hojas de matemática por grado, con respuestas. Se busca un tema, se abre la ficha y se elige nivel u hoja. Portada amarilla con hojas de papel y un lápiz. Generador de worksheets, word search en español.">'
    Path(sal).write_text(P.cascara(CFG, CFG["nombre"], "", v, extra=ex, inicio="#inicio", s="#sopas", m="#matematica", js=js), "utf-8")


def validar():
    """Revisa la lista completa de temas antes de guardarla. Termina con error si algo está mal."""
    import re
    mal, vistos = [], set()
    for t in SECC["sopa-de-letras"]:
        s, p = t.get("slug", "?"), t.get("palabras", "").split()
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s): mal.append(f"{s}: dirección inválida")
        if s in vistos: mal.append(f"{s}: repetido")
        vistos.add(s)
        if not t.get("nombre") or not t.get("grupo"): mal.append(f"{s}: falta nombre o grupo")
        if len(p) != 20 or len({G.limpiar(x) for x in p}) != 20: mal.append(f"{s}: tiene que haber 20 palabras distintas")
        if any(not re.fullmatch(r"[a-záéíóúüñ]{3,14}", x) for x in p): mal.append(f"{s}: palabra con caracteres o largo inválidos")
        e = comprobar("sopa-de-letras", t)
        if e: mal.append(f"{s}: {e[0]}")
        elif any(len(x["pal"]) != n[2] for x, n in zip(armar("sopa-de-letras", t), G.NIVELES)): mal.append(f"{s}: faltan palabras en algún nivel")
    print("\n".join(mal) or f"Todo bien: {len(vistos)} temas")
    print("En cola:", quedan(leer("estado.json", {"publicadas": {}, "rechazadas": {}})))
    sys.exit(bool(mal))


if __name__ == "__main__":
    if sys.argv[1:2] == ["vista"]: vista(sys.argv[2])
    elif sys.argv[1:2] == ["validar"]: validar()
    elif sys.argv[1:2] == ["diario"]:
        from google_visitas import visitas
        try: vis = visitas()
        except Exception as ex: print("Sin datos de Google hoy:", ex); vis = {}
        diario(d.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else d.date.today(), vis)
    else: print(__doc__)
