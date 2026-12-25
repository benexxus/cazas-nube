"""Stock de la fábrica: keywords «exploración» de semillas.md §5 que nunca se usaron, por idioma.

Uso (desde la raíz del clon de cazas-nube; solo librería estándar, Python 3.8+; no escribe nada):
  python3 cazas/nube/stock_fabrica.py [umbral=20] [cuantos=3]
      Una línea por idioma (total · usadas · nunca usadas), de menor a mayor stock, y la línea
      «REPONER: ...» con los `cuantos` idiomas de menor stock que están por debajo del umbral (o «REPONER: nada»).
  python3 cazas/nube/stock_fabrica.py dup < candidatas.txt
      Una keyword candidata por línea. Devuelve «NUEVA: kw» o «REPETIDA: kw → archivo(s)» para cada una, buscando
      en la lista única (keywords-ganadoras.csv y keywords-descartadas.txt), semillas.md, semillas-usadas.md, cola.md, bandeja.md, descartados.md y RAW/cazas-auto/. Reemplaza leer esos archivos.
Una keyword cuenta como usada si aparece (sin distinguir mayúsculas) en semillas-usadas.md, cola.md o RAW/cazas-auto/.
"""
import csv, re, sys, pathlib

R = pathlib.Path(".")
RX_IDIOMA = re.compile(r"^\*\*([A-Za-zÁÉÍÓÚáéíóúñ ]+?) \(")      # «**Japonés (ASIA: JP) — tanda 2**» -> Japonés
RX_EXPLO = re.compile(r"^- \*exploración\*")


def leer(f):
    p = R / f
    return p.read_text(encoding="utf-8") if p.exists() else ""


def norm(k):
    return " ".join(k.strip().strip("`").lower().split())


def probadas():
    """Las de la lista única: descartadas (una por línea) y ganadoras (3ª columna del csv). Comparación exacta."""
    g = list(csv.reader(leer("cazas/nube/keywords-ganadoras.csv").splitlines()))[1:]
    return {norm(l) for l in leer("cazas/nube/keywords-descartadas.txt").splitlines()} | {norm(r[2]) for r in g if len(r) > 2}


def main(umbral, cuantos):
    sec5 = leer("cazas/nube/semillas.md").split("\n## 5.", 1)
    if len(sec5) < 2:
        sys.exit("No encontré la sección «## 5.» en cazas/nube/semillas.md")
    sec5 = sec5[1].split("\n## ", 1)[0]
    por_idioma, idioma = {}, None
    for l in sec5.splitlines():
        m = RX_IDIOMA.match(l)
        if m:
            idioma = m.group(1).strip()
        elif idioma and RX_EXPLO.match(l):
            por_idioma.setdefault(idioma, set()).update(k.strip() for k in re.findall(r"`([^`]+)`", l))
    usado = "\n".join([leer("cazas/semillas-usadas.md"), leer("cazas/cola.md")] +
                      [f.read_text(encoding="utf-8") for f in sorted((R / "RAW/cazas-auto").glob("*.md"))]).lower()
    filas, vistas = [], probadas()
    for idioma, kws in por_idioma.items():
        nunca = [k for k in kws if k.lower() not in usado and norm(k) not in vistas]
        filas.append((len(nunca), idioma, len(kws)))
    filas.sort()
    for n, idioma, total in filas:
        print(f"{idioma}: {total} exploración · {total - n} usadas · {n} nunca usadas")
    reponer = [i for n, i, _ in filas if n < umbral][:cuantos]
    print("REPONER: " + (", ".join(reponer) if reponer else "nada"))


def dup():
    fuentes = ["cazas/nube/semillas.md", "cazas/semillas-usadas.md", "cazas/cola.md", "cazas/bandeja.md",
               "cazas/descartados.md"] + [str(f) for f in sorted((R / "RAW/cazas-auto").glob("*.md"))]
    textos, vistas = {f: leer(f).lower() for f in fuentes}, probadas()
    for kw in (l.strip().strip("`") for l in sys.stdin.read().splitlines()):
        if not kw:
            continue
        donde = ["lista única (ya probada)"] * (norm(kw) in vistas) + [pathlib.Path(f).name for f, t in textos.items() if kw.lower() in t]
        print(f"REPETIDA: {kw} → {', '.join(donde[:4])}{' …' if len(donde) > 4 else ''}" if donde else f"NUEVA: {kw}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); sys.stdin.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if a and a[0] == "dup":
        dup()
    else:
        main(int(a[0]) if a else 20, int(a[1]) if len(a) > 1 else 3)
