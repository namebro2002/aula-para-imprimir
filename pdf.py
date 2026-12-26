"""PDF en A4: tres hojas y, al final, las tres con respuestas."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

AQUI = Path(__file__).parent
for n in ("Nunito", "Nunito-Bold", "Baloo2-Bold"):
    pdfmetrics.registerFont(TTFont(n, str(AQUI / "fuentes" / f"{n}.ttf")))
W, H = 595.28, 841.89
TINTA, ROJO, AMAR, GRIS = map(HexColor, ("#1b2559", "#d93a2e", "#ffd23f", "#6a7196"))
SUP = {"⁴": "4", "⁵": "5"}


def cabeza(c, titulo, sub, resp, sitio):
    c.setFillColor(TINTA); t = 24
    while pdfmetrics.stringWidth(titulo, "Baloo2-Bold", t) > W - 100: t -= 1
    c.setFont("Baloo2-Bold", t); c.drawString(50, H - 62, titulo)
    c.setFont("Nunito", 11); c.setFillColor(GRIS); c.drawString(50, H - 80, sub)
    if resp:
        c.setFillColor(ROJO); c.setFont("Nunito-Bold", 13); c.drawString(50, H - 104, "Respuestas")
    else:
        c.setFillColor(TINTA); c.setFont("Nunito", 11)
        c.drawString(50, H - 106, "Nombre:"); c.drawString(385, H - 106, "Fecha:")
        c.setStrokeColor(GRIS); c.setLineWidth(.6); c.line(95, H - 108, 370, H - 108); c.line(420, H - 108, W - 50, H - 108)
    c.setFillColor(GRIS); c.setFont("Nunito", 9); c.drawCentredString(W / 2, 28, sitio)


def _nuevo(ruta, titulo, sitio):
    c = canvas.Canvas(str(ruta), pagesize=(W, H), invariant=1)
    c.setTitle(titulo); c.setAuthor(sitio); c.setLang("es") if hasattr(c, "setLang") else None
    return c


def sopa(ruta, titulo, niveles, sitio):
    c = _nuevo(ruta, titulo, sitio)
    for resp in (False, True):
        for s in niveles:
            cabeza(c, titulo, f"Nivel {s['nivel'].lower()}. {s['nota']}", resp, sitio)
            n = len(s["g"]); lado = 440; k = lado / n; x0 = (W - lado) / 2; y0 = H - 130
            cen = lambda x, y: (x0 + (x + .5) * k, y0 - (y + .5) * k)
            if resp:
                c.setStrokeColor(AMAR); c.setLineWidth(k * .72); c.setLineCap(1)
                for q in s["pal"]:
                    L = len(q["p"]) - 1
                    c.line(*cen(q["x"], q["y"]), *cen(q["x"] + q["dx"] * L, q["y"] + q["dy"] * L))
            c.setStrokeColor(TINTA); c.setLineWidth(1.4); c.roundRect(x0 - 8, y0 - lado - 8, lado + 16, lado + 16, 10)
            c.setFillColor(TINTA); c.setFont("Nunito-Bold", k * .62)
            for y, f in enumerate(s["g"]):
                for x, l in enumerate(f):
                    a, b = cen(x, y); c.drawCentredString(a, b - k * .22, l)
            c.setFont("Nunito-Bold", 13); y = y0 - lado - 40
            for i, q in enumerate(s["pal"]):
                c.drawString(50 + (i % 4) * 126, y - (i // 4) * 24, q["p"].upper())
            c.showPage()
    c.save()


def mate(ruta, m, hojas, sitio):
    c = _nuevo(ruta, m["nombre"], sitio)
    for resp in (False, True):
        for v, e in enumerate(hojas):
            cabeza(c, m["nombre"], f"Hoja {'ABC'[v]}. {m['explica']}" if len(m["explica"]) < 88 else f"Hoja {'ABC'[v]}", resp, sitio)
            for i, (t, r) in enumerate(e):
                if m["forma"] == "v":
                    x, y = 50 + (i % 4) * 124 + 88, H - 160 - (i // 4) * 130
                    a, op, b = t.split(" ")
                    c.setFillColor(GRIS); c.setFont("Nunito", 9); c.drawString(x - 88, y + 4, f"{i + 1}")
                    c.setFillColor(TINTA); c.setFont("Nunito-Bold", 22)
                    c.drawRightString(x, y, a); c.drawRightString(x, y - 28, b); c.drawString(x - 64, y - 28, op)
                    c.setStrokeColor(TINTA); c.setLineWidth(1.4); c.line(x - 68, y - 36, x + 4, y - 36)
                    if resp: c.setFillColor(ROJO); c.drawRightString(x, y - 60, r)
                else:
                    x, y = 50 + (i % 2) * 255, H - 165 - (i // 2) * 64
                    c.setFillColor(GRIS); c.setFont("Nunito", 9); c.drawString(x, y + 4, f"{i + 1}")
                    c.setFillColor(TINTA); c.setFont("Nunito-Bold", 17)
                    x += 20; igual = "" if "=" in t else " ="
                    for ch in t + igual:
                        if ch in SUP:
                            c.setFont("Nunito-Bold", 10); c.drawString(x, y + 7, SUP[ch]); x += 6; c.setFont("Nunito-Bold", 17)
                        else:
                            c.drawString(x, y, ch); x += pdfmetrics.stringWidth(ch, "Nunito-Bold", 17)
                    x += 8; tope = 50 + (i % 2) * 255 + 232
                    if resp: c.setFillColor(ROJO); c.drawString(x + 2, y, r)
                    elif "___" not in t: c.setStrokeColor(GRIS); c.setLineWidth(.8); c.line(x, y - 3, tope, y - 3)
            c.showPage()
    c.save()
