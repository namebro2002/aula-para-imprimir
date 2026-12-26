"""Control de calidad. No confía en el generador: lee la ficha terminada y la resuelve de nuevo.
Si algo no coincide, esa ficha no se publica."""
import re
from fractions import Fraction
from generadores import limpiar, PROHIBIDAS

DIR = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]


def buscar(g, w):
    """Resuelve la sopa como un jugador: prueba cada casilla y cada dirección."""
    n, hall = len(g), []
    for y in range(n):
        for x in range(n):
            for dx, dy in DIR:
                X, Y = x + dx * (len(w) - 1), y + dy * (len(w) - 1)
                if 0 <= X < n and 0 <= Y < n and all(g[y + dy * i][x + dx * i] == c for i, c in enumerate(w)):
                    hall.append((x, y, dx, dy))
    return hall


def revisar_sopa(s):
    err, n = [], len(s["g"])
    if any(len(f) != n for f in s["g"]): err.append("la cuadrícula no es cuadrada")
    for q in s["pal"]:
        h = buscar(s["g"], limpiar(q["p"]))
        if len(h) != 1: err.append(f"«{q['p']}» aparece {len(h)} veces")
        elif h[0] != (q["x"], q["y"], q["dx"], q["dy"]): err.append(f"«{q['p']}»: la solución marcada está mal")
    propias = " ".join(limpiar(q["p"]) for q in s["pal"])
    for m in PROHIBIDAS:
        if m not in propias and buscar(s["g"], m): err.append("se formó una palabra inapropiada")
    return err


def valor(t):
    """Calcula lo que está impreso en la ficha."""
    if m := re.fullmatch(r"(\d+)% de (\d+)", t): return Fraction(int(m[1]) * int(m[2]), 100)
    if m := re.fullmatch(r"MCD\((\d+), (\d+)\)", t):
        a, b = int(m[1]), int(m[2]); return max(d for d in range(1, min(a, b) + 1) if a % d == b % d == 0)
    if m := re.fullmatch(r"mcm\((\d+), (\d+)\)", t):
        a, b = int(m[1]), int(m[2]); return next(k for k in range(1, a * b + 1) if k % a == k % b == 0)
    t = t.replace("−", "-").replace("×", "*").replace("÷", "/").replace(",", ".")
    for s, n in zip("²³⁴⁵", "2345"): t = t.replace(s, f"**{n}")
    if not re.fullmatch(r"[\d\s+\-*/().]+", t): raise ValueError(t)
    return eval(re.sub(r"(?<!\*\*)\b(\d+(?:\.\d+)?)", r"Fraction('\1')", t), {"Fraction": Fraction})


def revisar_hoja(e):
    err = []
    if len(e) != 20 or len({t for t, _ in e}) != 20: err.append("hay ejercicios repetidos o faltan")
    for t, r in e:
        try:
            if "x" in t and "=" in t:
                izq, der = t.split("=")
                x = r.replace("x = ", "")
                ok = valor(izq.replace("x", f" × {x}").strip()) == valor(der.strip())
            elif "___" in t:
                izq, der = t.split("=")
                ok = valor(izq.replace("___", r).strip()) == valor(der.strip())
            elif "resto" in r:
                a, d = map(int, t.split(" ÷ ")); q, s = map(int, r.split(" resto "))
                ok = d * q + s == a and 0 < s < d
            else:
                ok = valor(t) == valor(r)
                if "/" in r:
                    f = valor(r); ok = ok and r == f"{f.numerator}/{f.denominator}"  # simplificada
        except Exception as ex:
            ok, r = False, f"{r} ({ex})"
        if not ok: err.append(f"{t} → {r}")
    return err
