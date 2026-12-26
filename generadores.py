"""Crea las fichas. Todo sale de una semilla fija por ficha: la misma ficha siempre queda igual."""
import random, unicodedata
from fractions import Fraction
from math import gcd

LETRAS = "AAAAEEEEIIOOOUUSSRRNNLLTTCDMPBGVFHJQZYÑX"
NIVELES = [
    ("Fácil", 10, 8, 8, [(1, 0), (0, 1)], "Las palabras van hacia la derecha o hacia abajo."),
    ("Medio", 13, 12, 11, [(1, 0), (0, 1), (1, 1), (1, -1)], "Se suman las diagonales."),
    ("Difícil", 16, 16, 14, [(1, 0), (0, 1), (1, 1), (1, -1), (-1, 0), (0, -1), (-1, -1), (-1, 1)],
     "Las palabras van en las ocho direcciones, también al revés."),
]
PROHIBIDAS = "PUTA PUTO MIERDA CULO PENE TETA CACA SEXO VERGA COÑO MATAR PORNO NAZI CAGA PEDO CONCHA".split()


def limpiar(p):
    """MAYÚSCULAS sin tildes, pero respetando la Ñ."""
    p = p.upper().replace("Ñ", "\0")
    p = "".join(c for c in unicodedata.normalize("NFD", p) if unicodedata.category(c) != "Mn")
    return p.replace("\0", "Ñ")


def lineas(g):
    n = len(g)
    for d in ((1, 0), (0, 1), (1, 1), (1, -1)):
        for y in range(n):
            for x in range(n):
                if 0 <= x - d[0] < n and 0 <= y - d[1] < n:
                    continue
                s, a, b = "", x, y
                while 0 <= a < n and 0 <= b < n:
                    s += g[b][a]; a += d[0]; b += d[1]
                yield s


def veces(g, w):
    t = 0
    for l in lineas(g):
        for v in {w, w[::-1]}:
            i = l.find(v)
            while i >= 0:
                t += 1; i = l.find(v, i + 1)
    return t


def sopa(tema, nivel):
    nombre, n, cuantas, maxl, dirs, nota = NIVELES[nivel]
    r = random.Random(f"sopa/{tema['slug']}/{nivel}")
    todas = [p for p in tema["palabras"].split() if len(p) <= maxl]
    for _ in range(4000):
        r.shuffle(todas)
        eleg = []
        for p in todas:
            w = limpiar(p)
            if all(w not in limpiar(q) and limpiar(q) not in w and w[::-1] not in limpiar(q) for q in eleg):
                eleg.append(p)
            if len(eleg) == cuantas:
                break
        g = [[None] * n for _ in range(n)]
        puestas = []
        for p in sorted(eleg, key=len, reverse=True):
            w = limpiar(p)
            for _ in range(300):
                dx, dy = r.choice(dirs)
                x, y = r.randrange(n), r.randrange(n)
                if not (0 <= x + dx * (len(w) - 1) < n and 0 <= y + dy * (len(w) - 1) < n):
                    continue
                if all(g[y + dy * i][x + dx * i] in (None, c) for i, c in enumerate(w)):
                    for i, c in enumerate(w):
                        g[y + dy * i][x + dx * i] = c
                    puestas.append({"p": p, "x": x, "y": y, "dx": dx, "dy": dy})
                    break
            else:
                break
        if len(puestas) < len(eleg):
            continue
        for _ in range(60):
            h = [[c or r.choice(LETRAS) for c in f] for f in g]
            propias = "|".join(limpiar(p) for p in eleg)
            if all(veces(h, limpiar(p)) == 1 for p in eleg) and \
               not any(veces(h, m) and m not in propias for m in PROHIBIDAS):
                return {"nivel": nombre, "nota": nota, "g": ["".join(f) for f in h],
                        "pal": sorted(puestas, key=lambda q: limpiar(q["p"]))}
    raise RuntimeError(f"No se pudo armar {tema['slug']} nivel {nombre}")


# ---------- matemática ----------
def f2(n): return f"{n / 10:.1f}".replace(".", ",")
def fr(q): return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"
def lleva(a, b): return any((a // 10 ** i % 10) + (b // 10 ** i % 10) > 9 for i in range(4))
def presta(a, b): return any((a // 10 ** i % 10) < (b // 10 ** i % 10) for i in range(4))


def _suma(lo, hi, regla=None):
    def f(r):
        while True:
            a, b = r.randint(lo, hi), r.randint(lo, hi)
            if regla is None or lleva(a, b) == regla:
                return f"{a} + {b}", str(a + b)
    return f

def _resta(lo, hi, regla=None):
    def f(r):
        while True:
            a, b = r.randint(lo, hi), r.randint(lo, hi)
            if a > b and (regla is None or presta(a, b) == regla):
                return f"{a} − {b}", str(a - b)
    return f

def _mult(A, B):
    def f(r):
        a, b = r.randint(*A), r.randint(*B)
        return f"{a} × {b}", str(a * b)
    return f

def _tabla(ts):
    def f(r):
        a, b = r.choice(ts), r.randint(1, 10)
        return f"{a} × {b}", str(a * b)
    return f

def _div(D, Q):
    def f(r):
        d, q = r.randint(*D), r.randint(*Q)
        return f"{d * q} ÷ {d}", str(q)
    return f

def _divr(D, Q):
    def f(r):
        d, q = r.randint(*D), r.randint(*Q); s = r.randint(1, d - 1)
        return f"{d * q + s} ÷ {d}", f"{q} resto {s}"
    return f

def _falta(m):
    def f(r):
        a, b = r.randint(1, m), r.randint(1, m)
        return f"___ + {b} = {a + b}", str(a)
    return f

def _frac(igual, op):
    def f(r):
        while True:
            d = r.randint(3, 10); e = d if igual else r.randint(2, 8)
            if not igual and d == e: continue
            a, b = Fraction(r.randint(1, d - 1), d), Fraction(r.randint(1, e - 1), e)
            na, nb = a.numerator * d // a.denominator, b.numerator * e // b.denominator
            if op == "−" and a <= b: continue
            return f"{na}/{d} {op} {nb}/{e}", fr(a + b if op == "+" else a - b)
    return f

def _simpl(r):
    while True:
        b = r.randint(2, 9); a = r.randint(1, b - 1); k = r.randint(2, 6)
        if gcd(a, b) == 1: return f"{a * k}/{b * k}", f"{a}/{b}"

def _dec(op):
    def f(r):
        a, b = sorted((r.randint(11, 99), r.randint(11, 99)), reverse=True)
        if a == b: a += 1
        return f"{f2(a)} {op} {f2(b)}", f2(a + b if op == "+" else a - b)
    return f

def _porc(r):
    p = r.choice([10, 20, 25, 50, 75]); n = r.randint(1, 20) * 20
    return f"{p}% de {n}", str(p * n // 100)

def _pot(r):
    b, e = r.choice([(b, 2) for b in range(2, 13)] + [(b, 3) for b in range(2, 7)] + [(2, 4), (2, 5), (3, 4), (10, 4)])
    return f"{b}{'²³⁴⁵'[e - 2]}", str(b ** e)

def _mcd(r):
    k = r.randint(2, 9); a, b = r.sample(range(2, 10), 2)
    return f"MCD({a * k}, {b * k})", str(gcd(a * k, b * k))

def _mcm(r):
    a, b = r.sample(range(2, 13), 2)
    return f"mcm({a}, {b})", str(a * b // gcd(a, b))

def _comb(r):
    a, b, c = r.randint(2, 20), r.randint(2, 9), r.randint(2, 9)
    return r.choice([(f"{a} + {b} × {c}", str(a + b * c)), (f"({a} + {b}) × {c}", str((a + b) * c)),
                     (f"{b * c + a} − {b} × {c}", str(a))])

def _ent(r):
    a, b = r.randint(-15, 15) or 4, r.randint(1, 15)
    s = str(a).replace("-", "−")
    return (f"{s} + {b}", str(a + b).replace("-", "−")) if r.random() < .5 else (f"{s} − {b}", str(a - b).replace("-", "−"))

def _ecu(r):
    x, a, b = r.randint(2, 12), r.randint(2, 9), r.randint(1, 20)
    return f"{a}x + {b} = {a * x + b}", f"x = {x}"


# slug, título, grado, forma (v = en columna, l = en línea), función, explicación
_M = [
 ("sumas-de-dos-cifras-llevando", "Sumas de dos cifras llevando", 2, "v", _suma(12, 89, True), "Cuando las unidades suman diez o más, se lleva una decena a la columna siguiente."),
 ("restas-de-dos-cifras-prestando", "Restas de dos cifras prestando", 2, "v", _resta(11, 98, True), "Si la cifra de arriba es menor que la de abajo, se le pide una decena a la columna de al lado."),
 ("tablas-del-2-al-5", "Tablas de multiplicar del 2 al 5", 2, "l", _tabla([2, 3, 4, 5]), "Multiplicar es sumar el mismo número varias veces: 3 × 4 es 4 + 4 + 4."),
 ("tablas-del-6-al-9", "Tablas de multiplicar del 6 al 9", 3, "l", _tabla([6, 7, 8, 9]), "Un truco: el orden no cambia el resultado, así que 8 × 3 es lo mismo que 3 × 8."),
 ("sumas-de-dos-cifras-sin-llevar", "Sumas de dos cifras sin llevar", 1, "v", _suma(11, 88, False), "Se suman primero las unidades y después las decenas. Ninguna columna pasa de nueve."),
 ("restas-de-dos-cifras-sin-prestar", "Restas de dos cifras sin prestar", 1, "v", _resta(11, 98, False), "Se restan primero las unidades y después las decenas. No hace falta pedir prestado."),
 ("divisiones-exactas", "Divisiones exactas de las tablas", 3, "l", _div((2, 9), (2, 10)), "Dividir es buscar el número que falta en la tabla: 24 ÷ 6 pregunta cuántas veces entra 6 en 24."),
 ("sumas-de-tres-cifras", "Sumas de tres cifras", 3, "v", _suma(112, 899), "Se trabaja de derecha a izquierda: unidades, decenas y centenas."),
 ("multiplicaciones-de-dos-cifras-por-una", "Multiplicaciones de dos cifras por una", 3, "v", _mult((12, 98), (3, 9)), "Primero se multiplican las unidades, luego las decenas, y se suma lo que se lleva."),
 ("divisiones-con-resto", "Divisiones con resto", 4, "l", _divr((3, 9), (2, 12)), "El resto siempre es menor que el divisor. Para comprobar: divisor por cociente, más el resto."),
 ("restas-de-tres-cifras", "Restas de tres cifras", 3, "v", _resta(112, 987), "Se ordenan centenas, decenas y unidades, y se resta de derecha a izquierda."),
 ("sumas-hasta-20", "Sumas hasta 20", 1, "l", _suma(1, 10), "Se puede empezar por el número mayor y contar hacia adelante."),
 ("restas-hasta-20", "Restas hasta 20", 1, "l", _resta(1, 20), "Se puede contar hacia atrás o pensar cuánto falta para llegar."),
 ("numero-que-falta", "El número que falta en la suma", 1, "l", _falta(12), "Para hallar el número escondido se resta: el total menos el número que se ve."),
 ("fracciones-suma-igual-denominador", "Suma de fracciones con igual denominador", 4, "l", _frac(True, "+"), "Se suman los numeradores y el denominador queda igual. Al final, se simplifica."),
 ("fracciones-suma-distinto-denominador", "Suma de fracciones con distinto denominador", 5, "l", _frac(False, "+"), "Primero se buscan fracciones equivalentes con el mismo denominador."),
 ("fracciones-resta-distinto-denominador", "Resta de fracciones con distinto denominador", 5, "l", _frac(False, "−"), "Se llevan a un mismo denominador y se restan los numeradores."),
 ("simplificar-fracciones", "Simplificar fracciones", 5, "l", _simpl, "Se divide arriba y abajo por el mismo número hasta que no se pueda más."),
 ("multiplicaciones-de-tres-cifras-por-una", "Multiplicaciones de tres cifras por una", 4, "v", _mult((112, 987), (3, 9)), "Se multiplica cifra por cifra, de derecha a izquierda."),
 ("multiplicaciones-de-dos-cifras", "Multiplicaciones de dos cifras por dos cifras", 4, "v", _mult((12, 98), (12, 98)), "Se hace una multiplicación por las unidades, otra por las decenas y se suman."),
 ("suma-de-decimales", "Suma de números decimales", 5, "v", _dec("+"), "La coma va siempre debajo de la coma."),
 ("resta-de-decimales", "Resta de números decimales", 5, "v", _dec("−"), "La coma va siempre debajo de la coma."),
 ("porcentajes", "Porcentajes", 6, "l", _porc, "El 10% se obtiene dividiendo por diez; el 50% es la mitad y el 25%, la cuarta parte."),
 ("potencias", "Potencias", 6, "l", _pot, "El exponente dice cuántas veces se multiplica la base por sí misma."),
 ("maximo-comun-divisor", "Máximo común divisor", 6, "l", _mcd, "Es el número más grande que divide exactamente a los dos."),
 ("minimo-comun-multiplo", "Mínimo común múltiplo", 6, "l", _mcm, "Es el número más chico que aparece en las tablas de los dos."),
 ("operaciones-combinadas", "Operaciones combinadas", 5, "l", _comb, "Primero los paréntesis, después las multiplicaciones y al final las sumas y restas."),
 ("numeros-enteros", "Suma y resta de números enteros", 7, "l", _ent, "En la recta numérica, sumar es avanzar a la derecha y restar es ir a la izquierda."),
 ("ecuaciones-de-primer-grado", "Ecuaciones de primer grado", 7, "l", _ecu, "Lo que suma pasa restando y lo que multiplica pasa dividiendo."),
]
MATE = [dict(zip(("slug", "nombre", "grado", "forma", "f", "explica"), m)) for m in _M]
for t in range(2, 10):
    MATE.append({"slug": f"tabla-del-{t}", "nombre": f"Tabla del {t}", "grado": 2 if t < 6 else 3, "forma": "l",
                 "f": None, "tabla": t, "explica": f"Los resultados van de {t} en {t}: {t}, {2*t}, {3*t}, {4*t}…"})


def hoja(m, v):
    """20 ejercicios distintos entre sí."""
    r = random.Random(f"mate/{m['slug']}/{v}")
    if m.get("tabla"):
        t = m["tabla"]
        e = [(f"{t} × {i}", str(t * i)) for i in range(1, 11)] + [(f"{t * i} ÷ {t}", str(i)) for i in range(1, 11)]
        r.shuffle(e)
        return e
    vistos, e = set(), []
    while len(e) < 20:
        q = m["f"](r)
        if q[0] not in vistos:
            vistos.add(q[0]); e.append(q)
    return e
