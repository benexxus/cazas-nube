"""ganadoras.py — la lista única de keywords (Carlos, 2026-12-25: «solo deben quedar las palabras que han traido productos»).

Dos archivos, idénticos en la PC (Cerebro/wiki/cazas/) y en la nube (cazas/nube/):
  keywords-ganadoras.csv    zona, paises, keyword, pagina, ultima  -> las que trajeron un producto. Es lo único que se vuelve a buscar.
  keywords-descartadas.txt  una por línea -> no trajeron nada. No se lee ni se busca: solo la usan los scripts para no repetirlas.

  python3 skills/cazar/scripts/ganadoras.py lista <EN|BR|ES|EU|ESTE|ASIA> [--max 8] [--hoy AAAA-MM-DD]
      Las ganadoras que ya cumplieron 15 días sin usarse, la más vieja primero, con sus países.
  python3 skills/cazar/scripts/ganadoras.py dup < candidatas.txt
      Una por línea. NUEVA (se puede buscar) · GANADORA (ya está en la lista) · DESCARTADA (no se busca).
  python3 skills/cazar/scripts/ganadoras.py cerrar [--hoy AAAA-MM-DD]
      Al terminar la corrida, después de anotar las keywords en el registro. La que trajo un producto entra a la lista (o
      actualiza su fecha); la que no, pasa a descartadas. Del registro se borran las descartadas con más de 14 días.
      Registro: cazas/semillas-usadas.md en la nube (trajo producto = [pasa], conocida, ya cazada, tarjeta) y
      keywords-usadas.csv en la PC (trajo producto = columna con10 en 1).
  python3 skills/cazar/scripts/ganadoras.py unir <carpeta 1> <carpeta 2>
      Deja iguales las dos listas de las dos carpetas (PC y clon de la nube). Una ganadora nunca queda en descartadas.
Python 3.8+, solo librería estándar.
"""
import argparse, csv, datetime, io, os, pathlib, re, sys

CAMPOS = ["zona", "paises", "keyword", "pagina", "ultima"]
PLAZO, DIAS_REGISTRO = 15, 14
ZONAS = {"EN": "US GB CA AU", "BR": "BR", "ES": "CO MX ES CL PE", "EU": "IT FR DE PT AT CH NL BE", "ESTE": "RO PL CZ HU", "ASIA": "JP TW KR"}
RX_FECHA = re.compile(r"\d{4}-\d{2}-\d{2}")
RX_TRAJO = re.compile(r"\[pasa|conocid|ya cazad|ya en (la )?bandeja|ya tarjeta|con tarjeta|→ tarjeta|, tarjeta\]", re.I)
D = datetime.date.fromisoformat


def norm(k):
    return " ".join(k.strip().strip("`").lower().split())


def carpeta():
    nube = pathlib.Path("cazas/nube")
    return nube if nube.is_dir() else pathlib.Path(os.environ.get("CEREBRO", r"D:\Mi Negocio\CEREBRO NEGOCIO\Cerebro")) / "wiki" / "cazas"


def escribir(p, texto):
    t = p.with_name(p.name + ".tmp")
    with open(t, "w", encoding="utf-8", newline="\n") as f:
        f.write(texto)
    os.replace(t, p)


def leer(d):
    g, p, q = {}, d / "keywords-ganadoras.csv", d / "keywords-descartadas.txt"
    if p.exists():
        with open(p, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                g[r["zona"], norm(r["keyword"])] = r
    return g, {norm(l) for l in q.read_text(encoding="utf-8").splitlines() if l.strip()} if q.exists() else set()


def guardar(d, g, x):
    x = x - {k for _, k in g}
    s = io.StringIO()
    w = csv.DictWriter(s, CAMPOS, lineterminator="\n")
    w.writeheader()
    w.writerows(sorted(g.values(), key=lambda r: (list(ZONAS).index(r["zona"]), r["paises"], norm(r["keyword"]))))
    escribir(d / "keywords-ganadoras.csv", s.getvalue())
    escribir(d / "keywords-descartadas.txt", "\n".join(sorted(x)) + "\n")


def sumar(g, r):
    """Agrega o actualiza una ganadora: junta los países y se queda con la fecha más nueva."""
    k = r["zona"], norm(r["keyword"])
    v = g.get(k)
    if not v:
        g[k] = dict(r)
        return
    ps = set(v["paises"].split()) | set(r["paises"].split())
    g[k] = dict(v, paises=" ".join(p for p in ZONAS[r["zona"]].split() if p in ps), ultima=max(v["ultima"], r["ultima"]), pagina=v["pagina"] or r["pagina"])


def pagina(res):
    """El nombre de la página del resultado, sin el país ni los conteos que lleva pegados."""
    ts = [t for t in re.split(r" · |; ", res) if not re.match(r"sirve$|\d+ anuncios", t.strip())] or [res]
    tramo = next((t for t in ts if RX_TRAJO.search(t)), ts[0])
    tramo = re.sub(r"^[A-Z]{2}: ", "", tramo.split("[")[0].split(" · ")[0].strip())
    return re.split(r"\s+(?:[A-Z]{2}\s+)?[≥~(]?\s*\d", tramo)[0].strip(" ,")[:60]


def registro_nube(p):
    lineas = p.read_text(encoding="utf-8").splitlines()
    for i, l in enumerate(lineas):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) >= 6 and RX_FECHA.fullmatch(c[0]):
            m = re.search(r"\(([^()]*)\)\s*$", c[4])
            yield i, c[0], c[3], (m.group(1) if m else "") or ZONAS.get(c[1].split()[0], ""), c[5], bool(RX_TRAJO.search(c[5]))


def registro_pc(p):
    with open(p, encoding="utf-8", newline="") as f:
        for i, r in enumerate(csv.DictReader(f)):
            yield i, r["fecha"], r["keyword"], r["paises"], r["resultado"], r["con10"] == "1"


def cerrar(d, hoy):
    en_nube = d.name == "nube"
    p = d.parent / "semillas-usadas.md" if en_nube else d / "keywords-usadas.csv"
    g, x = leer(d)
    filas = list((registro_nube if en_nube else registro_pc)(p))
    trajo, nuevas, fuera = {norm(f[2]) for f in filas if f[5]} | {k for _, k in g}, 0, set()
    for i, fecha, kw, paises, res, si in filas:
        k, ps = norm(kw), set(re.findall(r"\b[A-Z]{2}\b", paises))
        for z, todos in ZONAS.items():
            hay = [q for q in todos.split() if q in ps]
            if hay and si:
                nuevas += (z, k) not in g
                sumar(g, dict(zona=z, paises=" ".join(hay), keyword=kw.strip("`"), pagina=pagina(res), ultima=fecha))
            elif hay and (z, k) in g:
                g[z, k]["ultima"] = max(g[z, k]["ultima"], fecha)
        if k not in trajo:
            x.add(k)
            if (hoy - D(fecha)).days > DIAS_REGISTRO:
                fuera.add(i)
    guardar(d, g, x)
    if fuera and en_nube:
        ls = p.read_text(encoding="utf-8").splitlines()
        escribir(p, "\n".join(l for i, l in enumerate(ls) if i not in fuera) + "\n")
    elif fuera:
        with open(p, encoding="utf-8", newline="") as f:
            rd = csv.DictReader(f)
            rs, campos = list(rd), rd.fieldnames
        s = io.StringIO()
        w = csv.DictWriter(s, campos, lineterminator="\n")
        w.writeheader()
        w.writerows(r for i, r in enumerate(rs) if i not in fuera)
        escribir(p, s.getvalue())
    print(f"{nuevas} ganadoras nuevas · {len(g)} en la lista · {len(x)} descartadas · {len(fuera)} filas viejas borradas del registro")


def main():
    for s in (sys.stdout, sys.stdin, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["lista", "dup", "cerrar", "unir"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--hoy", default=datetime.date.today().isoformat())
    ap.add_argument("--max", type=int, default=8)
    a = ap.parse_args()
    hoy = D(a.hoy)
    if a.cmd == "unir":
        ds = [pathlib.Path(p) for p in a.args]
        if len(ds) != 2 or not all((d / "keywords-ganadoras.csv").exists() for d in ds):
            sys.exit("Van dos carpetas que ya tengan keywords-ganadoras.csv")
        g, x = leer(ds[0])
        g2, x2 = leer(ds[1])
        for r in g2.values():
            sumar(g, r)
        for d in ds:
            guardar(d, g, x | x2)
        print(f"iguales: {len(g)} ganadoras · {len((x | x2) - {k for _, k in g})} descartadas")
        return
    d = carpeta()
    if a.cmd == "cerrar":
        return cerrar(d, hoy)
    g, x = leer(d)
    if not g:
        sys.exit(f"Lista vacía o inexistente en {d}")
    if a.cmd == "dup":
        kws = {k for _, k in g}
        for l in sys.stdin.read().splitlines():
            if l.strip():
                k = norm(l.lstrip("\ufeff"))
                print(("GANADORA" if k in kws else "DESCARTADA" if k in x else "NUEVA") + f": {l.strip()}")
        return
    z = a.args[0].upper() if a.args else ""
    if z not in ZONAS:
        sys.exit("Falta la zona: " + ", ".join(ZONAS))
    zona = sorted((r for r in g.values() if r["zona"] == z), key=lambda r: (r["ultima"], r["keyword"]))
    libres = [r for r in zona if D(r["ultima"]) + datetime.timedelta(PLAZO) <= hoy]
    print(f"{z}: {len(zona)} ganadoras · {len(libres)} cumplieron {PLAZO} días · van {min(len(libres), a.max)}")
    for r in libres[:a.max]:
        print(f"{r['keyword']} · {r['paises']} · trajo {r['pagina']} · última {r['ultima']}")
    if len(libres) < len(zona):
        prox = min(D(r["ultima"]) for r in zona if r not in libres) + datetime.timedelta(PLAZO)
        print(f"en espera: {len(zona) - len(libres)}, la próxima se libera el {prox}")


if __name__ == "__main__":
    main()
