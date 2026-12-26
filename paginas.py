"""Arma el HTML. La misma función sirve para la web real y para la vista previa."""
from html import escape as E
from generadores import NIVELES

GRADO = lambda g: ("1.er", "2.º", "3.er", "4.º", "5.º", "6.º", "7.º")[g - 1] + " grado"
CSS = """:root{color-scheme:light dark;--bg:light-dark(#fff,#141b40);--ink:light-dark(#1b2559,#f3f4ff);--suave:light-dark(#525a80,#b9c0e6);--am:#ffd23f;--rojo:light-dark(#d93a2e,#ff8d80);--raya:light-dark(#cfd4ea,#3b447a);--campo:light-dark(#e6ebff,#202a5c)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:500 17px/1.55 Nunito,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:'Baloo 2',Nunito,sans-serif;line-height:1.05;margin:0;text-wrap:balance}h1{font-size:clamp(34px,5vw,52px)}h2{font-size:clamp(27px,3.4vw,36px)}
a{color:inherit}p{margin:.6em 0;max-width:62ch}
.b{padding:clamp(28px,4vw,56px) max(16px,calc(50vw - 600px),3vw)}
.am{background:var(--am);color:#1b2559}
button,.bt{font:700 17px Nunito,sans-serif;min-height:46px;padding:9px 20px;border:2px solid currentColor;border-radius:12px;background:transparent;color:inherit;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}
.lleno{background:#1b2559;color:#fff;border-color:#1b2559}[aria-pressed=true]{background:light-dark(#1b2559,#ffd23f);color:light-dark(#fff,#1b2559);border-color:light-dark(#1b2559,#ffd23f)}
:focus-visible{outline:3px solid var(--rojo);outline-offset:3px}
header.t{background:var(--am);color:#1b2559;display:flex;gap:6px 24px;flex-wrap:wrap;align-items:center;padding-block:14px}header.t a{text-decoration:none;font-weight:700;padding:8px 0}header.t a:first-child{font:700 25px 'Baloo 2',Nunito,sans-serif;margin-right:auto}
footer{background:#1b2559;color:#fff}
.papel{background:#fff;color:#1b2559;color-scheme:light;box-shadow:0 1px 0 #c9cfe8,0 14px 30px #1b255926;padding:clamp(18px,3vw,38px)}
.papel h3{font-size:clamp(22px,3vw,30px)}.lin{display:flex;gap:18px;font-size:15px;margin:14px 0 18px}.lin span{border-bottom:1.5px solid #9aa2c7;flex:1}.lin span+span{flex:.5}
svg text{font:700 13px Nunito,sans-serif;fill:#1b2559;text-anchor:middle}svg line{stroke:#ffd23f;stroke-width:14;stroke-linecap:round}
.papel svg{display:block;width:100%;max-width:600px;margin:auto;border:2px solid #1b2559;border-radius:12px}.papel line{visibility:hidden}.ver line{visibility:visible}
.pal{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:4px 14px;padding:0;margin:20px auto 0;max-width:600px;font-weight:700}
.ej{list-style:none;padding:0;margin:0;display:grid;gap:26px 18px;font-weight:700;font-variant-numeric:tabular-nums}.v{grid-template-columns:repeat(auto-fill,minmax(110px,1fr));font-size:23px}.l{grid-template-columns:repeat(auto-fill,minmax(235px,1fr));font-size:20px}
.v li{width:96px;text-align:right;line-height:1.35;display:grid;grid-template-columns:auto 1fr}.v li>*{grid-column:2}.v li i{grid-column:1;grid-row:2;font-style:normal}.v li b{grid-column:1/3;border-top:2px solid;min-height:34px}
.ej b{color:#d93a2e}.l li{display:flex;gap:8px;align-items:baseline}.l b{flex:1;border-bottom:1.5px solid #9aa2c7;min-height:28px}.l .n b{border:0}.ej b span{visibility:hidden}.ver b span{visibility:visible}
@media(max-width:560px){header.t{column-gap:14px}header.t a{font-size:15px}header.t{padding-block:10px 4px}header.t a:first-child{font-size:22px;flex-basis:100%;padding-bottom:0}.ma a{grid-template-columns:112px 1fr}.v{font-size:20px}.l{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
@media print{header.t,footer,.no{display:none!important}body,.b{background:#fff!important;padding:0!important}.papel{box-shadow:none;padding:0}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
.tabs{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0}.mesa{background:var(--campo)}.mesa .papel{max-width:800px;margin:auto}.papel[hidden]{display:none}
.mas{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.hero{display:grid;grid-template-columns:1fr 1.05fr;gap:24px;align-items:center;padding-block:10px 0;overflow:hidden}.hero .txt{padding-bottom:clamp(24px,4vw,56px)}
.hero input{width:100%;max-width:420px;font:500 17px Nunito,sans-serif;min-height:50px;padding:8px 16px;border:2px solid #1b2559;border-radius:12px;background:#fff;color:#1b2559;margin-top:6px}
.aba{position:relative;height:clamp(300px,38vw,470px)}.aba>div{position:absolute;width:56%;background:#fff;padding:4%;box-shadow:0 10px 24px #6b4b0040}.aba svg{width:100%;display:block}.aba h3{font-size:clamp(15px,1.7vw,21px);margin-bottom:10px}
.aba>div:nth-child(1){left:0;top:16%;transform:rotate(-8deg)}.aba>div:nth-child(2){right:0;top:20%;transform:rotate(9deg)}.aba>div:nth-child(3){left:21%;top:5%}
.aba .cu{display:grid;grid-template-columns:1fr 1fr;gap:14px 10px;font:700 clamp(14px,1.8vw,22px)/1.3 Nunito,sans-serif;white-space:nowrap}
.aba>svg.lapiz{position:absolute;width:62%;left:32%;bottom:5%;transform:rotate(-14deg)}
@media(max-width:640px){.hero{grid-template-columns:1fr}.hero .txt{padding-bottom:0}.aba{height:78vw}}
.gr{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(210px,45%),1fr));gap:18px;margin-top:22px}.gr a{text-decoration:none;font:700 20px/1.15 'Baloo 2',Nunito,sans-serif}.gr svg{display:block;width:100%;background:#fff;border:2px solid var(--ink);border-radius:12px;margin-bottom:8px}.gr a:hover{color:var(--rojo)}
.ma{background:var(--campo)}.ma h3{font-size:22px;margin:26px 0 4px}.ma a{display:grid;grid-template-columns:minmax(120px,190px) 1fr;gap:20px;align-items:center;text-decoration:none;padding:12px 0;border-top:1.5px solid var(--raya);font-weight:700}.ma a:hover{color:var(--rojo)}.ma strong{font:700 clamp(22px,3vw,30px) 'Baloo 2',Nunito,sans-serif;white-space:nowrap}
"""
JS = """{document.querySelectorAll('.ficha').forEach(f=>{const h=[...f.querySelectorAll('.papel')],t=[...f.querySelectorAll('.tabs [data-i]')],r=f.querySelector('.resp');
const ir=n=>{h.forEach((x,i)=>x.hidden=i!==n);t.forEach((x,i)=>x.setAttribute('aria-pressed',i===n))};t.forEach((x,i)=>x.onclick=()=>ir(i));ir(0);
r.onclick=()=>{const s=f.classList.toggle('ver');r.setAttribute('aria-pressed',s);r.textContent=s?'Ocultar respuestas':'Ver respuestas'};const p=f.querySelector('.imp');if(p)p.onclick=()=>print()});
const q=document.getElementById('buscar');if(q){const n=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');q.oninput=()=>{let c=0;document.querySelectorAll('[data-f]').forEach(a=>{a.hidden=!n(a.dataset.f).includes(n(q.value.trim()));a.style.display=a.hidden?'none':'';c+=!a.hidden});document.querySelectorAll('.ma section').forEach(s=>s.style.display=s.querySelector('a:not([hidden])')?'':'none');document.getElementById('cuantas').textContent=q.value.trim()?(c?c+(c===1?' ficha encontrada':' fichas encontradas'):'No hay fichas con esa palabra'):''}}}"""
LAPIZ = '<svg class="lapiz" viewBox="0 0 300 40" aria-hidden="true"><path d="M8 20 48 4v32z" fill="#f6d7ae"/><path d="M8 20 22 14.4v11.2z" fill="#1b2559"/><path d="M48 4h196v11H48z" fill="#ff7a6e"/><path d="M48 15h196v11H48z" fill="#ef4b3f"/><path d="M48 26h196v10H48z" fill="#b92f25"/><path d="M244 4h22v32h-22z" fill="#c9cfe8"/><path d="M251 4h3v32h-3zM258 4h3v32h-3z" fill="#8d96bf"/><path d="M266 4h20a10 10 0 0 1 10 10v12a10 10 0 0 1-10 10h-20z" fill="#1b2559"/></svg>'


def rejilla(s, filas=None, marcas=99):
    n = len(s["g"]); alto = (filas or n) * 20
    L = "".join(f'<line x1="{q["x"]*20+10}" y1="{q["y"]*20+10}" x2="{(q["x"]+q["dx"]*(len(q["p"])-1))*20+10}" y2="{(q["y"]+q["dy"]*(len(q["p"])-1))*20+10}"/>'
                for q in s["pal"][:marcas])
    T = "".join(f'<text x="{" ".join(str(x*20+10) for x in range(n))}" y="{y*20+14.5}">{f}</text>' for y, f in enumerate(s["g"][:filas]))
    return f'<svg viewBox="0 0 {n*20} {alto}" role="img" aria-label="Cuadrícula de letras de {n} por {n}">{L}{T}</svg>'


LIN = '<div class="lin"><span>Nombre:</span><span>Fecha:</span></div>'


def _pagina(o, h1, intro, etiquetas, hojas, texto, hermanas, enlace, vista):
    b = "".join(f'<button type="button" data-i>{e}</button>' for e in etiquetas)
    acc = '<p class="no">En la web publicada, aquí van los botones para descargar el PDF e imprimir.</p>' if vista else \
        f'<a class="bt lleno" href="{o["slug"]}.pdf" download>Descargar PDF</a> <button type="button" class="imp">Imprimir esta hoja</button>'
    otras = "".join(f'<a class="bt" href="{enlace(x)}">{E(x["nombre"])}</a>' for x in hermanas)
    return f'''<main class="ficha"><div class="b am no"><h1>{h1}</h1><p>{intro}</p><div class="tabs" style="margin-bottom:0">{acc}</div></div>
<div class="b mesa"><div class="tabs no" style="max-width:800px;margin:0 auto 20px">{b}<button type="button" class="resp" aria-pressed="false">Ver respuestas</button></div>{"".join(hojas)}</div>
<div class="b no">{texto}<h2 style="margin-top:36px">Más fichas</h2><div class="mas">{otras}</div></div></main>'''


def pag_sopa(t, niv, hermanas, enlace, vista=False):
    hs = [f'<section class="papel"><h3>{E(t["nombre"])}, nivel {s["nivel"].lower()}</h3>{LIN}{rejilla(s)}<ul class="pal">' +
          "".join(f'<li>{E(q["p"].upper())}</li>' for q in s["pal"]) + "</ul></section>" for s in niv]
    tx = "<h2>Qué nivel elegir</h2>" + "".join(f'<p><strong>{s["nivel"]}:</strong> {len(s["pal"])} palabras en una cuadrícula de {len(s["g"])} por {len(s["g"])}. {s["nota"]}</p>' for s in niv)
    return _pagina(t, f'Sopa de letras: {E(t["nombre"].lower() if not t["nombre"].startswith("Países") else t["nombre"])}',
                   f'Tres sopas de letras para imprimir en A4, de fácil a difícil, con {sum(len(s["pal"]) for s in niv)} palabras para buscar y las respuestas al final.',
                   [s["nivel"] for s in niv], hs, tx, hermanas, enlace, vista)


def ejercicio(m, t, r):
    if m["forma"] == "v":
        a, op, b = t.split(" ")
        return f'<li><span>{a}</span><i>{op}</i><span>{b}</span><b><span>{r}</span></b></li>'
    if "___" in t: return f'<li class="n">{t}<b><span>{r}</span></b></li>'
    return f'<li>{t}{"" if "=" in t else " ="}<b><span>{r}</span></b></li>'


def pag_mate(m, hojas, hermanas, enlace, vista=False):
    hs = [f'<section class="papel"><h3>{E(m["nombre"])}, hoja {"ABC"[i]}</h3>{LIN}<ol class="ej {m["forma"]}">' +
          "".join(ejercicio(m, t, r) for t, r in e) + "</ol></section>" for i, e in enumerate(hojas)]
    t, r = hojas[0][0]
    tx = f'<h2>Cómo se resuelve</h2><p>{E(m["explica"])}</p><p>Ejemplo: {t}{"" if "=" in t else " = " + r}{", entonces " + (r if "x" in r else "el número es " + r) if "=" in t else ""}.</p><p>Las hojas A, B y C tienen ejercicios distintos, para repartir en clase o practicar varios días.</p>'
    return _pagina(m, E(m["nombre"]), f'Tres hojas de 20 ejercicios para {GRADO(m["grado"])}, listas para imprimir en A4 y con las respuestas al final.',
                   [f"Hoja {x}" for x in "ABC"], hs, tx, hermanas, enlace, vista)


def portada(cfg, sopas, mates, enlace):
    s0, m0 = sopas[0], mates[0]
    ej = "".join(f"<span>{t}</span>" for t, _ in mates[1][1][0][:8]); ej2 = "".join(f"<span>{t} =</span>" for t, _ in (mates[2][1][0][:8]))
    cards = "".join(f'<a href="{enlace(t)}" data-f="{E(t["nombre"]+" sopa de letras "+t["palabras"])}">{rejilla(n[0], 6, 5)}{E(t["nombre"])}</a>' for t, n in sopas)
    gr = ""
    for g in sorted({m["grado"] for m, _ in mates}):
        gr += f"<section><h3>{GRADO(g)}</h3>" + "".join(
            f'<a href="{enlace(m)}" data-f="{E(m["nombre"]+" matemática "+GRADO(g))}"><strong>{h[0][0][0]}</strong>{E(m["nombre"])}</a>' for m, h in mates if m["grado"] == g) + "</section>"
    return f'''<main><div class="b am hero"><div class="txt"><h1>Fichas para la escuela, listas para imprimir</h1><p>Sopas de letras y hojas de matemática gratis, cada una en tres versiones y con respuestas.</p>
<label for="buscar"><strong>Buscar un tema</strong></label><input id="buscar" type="search" placeholder="animales, tablas, 3.er grado" autocomplete="off"><div id="cuantas" role="status" style="min-height:28px"></div></div>
<div class="aba" aria-hidden="true"><div><h3>{E(mates[1][0]["nombre"])}</h3><div class="cu">{ej}</div></div><div><h3>{E(mates[2][0]["nombre"])}</h3><div class="cu">{ej2}</div></div><div><h3>{E(s0[0]["nombre"])}</h3>{rejilla(s0[1][0])}</div>{LAPIZ}</div></div>
<div class="b" id="sopas"><h2>Sopas de letras</h2><div class="gr">{cards}</div></div>
<div class="b ma" id="matematica"><h2>Matemática por grado</h2>{gr}</div></main>'''


FUENTES = '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700&family=Nunito:wght@500;700&display=swap">'


def cascara(cfg, titulo, desc, cuerpo, canon="", extra="", inicio="/", s="/#sopas", m="/#matematica", js=JS):
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>{E(titulo)}</title>
{extra or f'<meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">'}
<meta name="viewport" content="width=device-width,initial-scale=1">{FUENTES}
<style>{CSS}</style></head><body>
<header class="t b"><a href="{inicio}">{E(cfg["nombre"])}</a><a href="{s}">Sopas de letras</a><a href="{m}">Matemática</a></header>
{cuerpo}
<footer class="b"><strong>{E(cfg["nombre"])}</strong><p>Material gratis para usar en casa y en el aula. Las respuestas se comprueban con un programa antes de publicar cada ficha.</p></footer>
<script>{js}</script></body></html>'''
