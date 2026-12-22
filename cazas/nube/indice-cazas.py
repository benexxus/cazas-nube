"""Índice compacto del repo cazas-nube: reemplaza leer enteros bandeja.md y semillas-usadas.md.

Correr desde la raíz del clon. Solo librería estándar (Python 3.8+). No escribe nada.

  python3 cazas/nube/indice-cazas.py bandeja
      Una línea por tarjeta 🎯 (todas las secciones): sección · fecha · sesión · anunciante · page_id · slug.
      Sirve para no duplicar. Las tarjetas sin link a la Library salen con «sin page_id»: cruzalas por nombre.

  python3 cazas/nube/indice-cazas.py hoy [AAAA-MM-DD]
      Texto COMPLETO (tal cual) de lo que el informe Opus tiene que trabajar ese día: la lista
      «🔎 Para re-contar en la PC», las tarjetas con esa fecha y los bloques «Señales del día» de esa fecha.

  python3 cazas/nube/indice-cazas.py semillas <Idioma> [AAAA-MM-DD]
      Huellas del idioma (§1 de semillas.md) en el orden de uso de §0: nunca usadas, después las que cumplieron su plazo
      (15 días; 3 si trajo anuncios pero ninguna página con 10+), la más vieja primero. Las que dieron «cero activo» no vuelven (Carlos, 2026-12-22). Una huella cuenta como usada si aparece en semillas-usadas.md, en cola.md o en
      RAW/cazas-auto/ (la fecha sale de la fila o del nombre del archivo). Ante la duda, la marca usada:
      puede saltear una semilla, nunca repetir una.

  python3 cazas/nube/indice-cazas.py ya-visto <page_id o nombre> [...]
      Busca en bandeja.md, descartados.md y bandeja-historico.md (si existe) y devuelve las líneas que lo nombran.

  python3 cazas/nube/indice-cazas.py ids
      Todos los page_id ya vistos (bandeja + descartados + histórico), uno por línea.

  python3 cazas/nube/indice-cazas.py agenda [AAAA-MM-DD] [máximo]
      Lo que vence en cazas/agenda-reconteos.md: filas «pendiente» con fecha <= ese día (por defecto hoy),
      la más vieja primero, hasta «máximo» (por defecto 40), cada una con su número de línea para editarla
      sin leer la agenda entera. Al final, cuántas quedan para después y cuántas pendientes futuras hay.

  python3 cazas/nube/indice-cazas.py cola <SESIÓN> [AAAA-MM-DD]
      cola.md para la corrida de esa sesión (EN, BR, ES, EU, ESTE, ASIA), en vez de leerla entera: todo igual
      salvo dos tablas. «Ronda diaria de operadores» trae solo las filas de la sesión y «Bitácora de la cola»
      solo las filas de los últimos 7 días, con fecha, sesión, modo y nodo (lo que hace falta para no repetir
      un nodo tocado hace < 7 días).
      El árbol, las trampas, los operadores a seguir y la rotación salen enteros. Cada línea lleva su número
      en el archivo real, para editarla sin releerla entera. El lint del domingo lee cola.md entera.

  python3 cazas/nube/indice-cazas.py skill
      skills/cazar/SKILL.md sin las secciones que en la nube no se usan (las de la PC: fábrica de keywords,
      arbitraje, re-conteo en la PC y scripts de tablero). El resto sale tal cual. El archivo no se toca:
      sigue siendo el mismo que la skill de la PC.
"""
import re, sys, datetime, pathlib, collections

R = pathlib.Path(".")
RX_PAGE = re.compile(r"view_all_page_id=(\d{10,20})")
RX_FECHA = re.compile(r"\d{4}-\d{2}-\d{2}")
MESES = "ene feb mar abr may jun jul ago sep oct nov dic".split()
PLAZO_SIN10 = 3                                                # trajo anuncios pero ninguna página con 10+
PLAZO_KW = 15                                                  # días sin repetir una keyword (Carlos, 2026-12-22)
RX_CERO = re.compile(r"^(ninguna\s*)?\(?\s*(cero\b(?! útil)|0 activos?\b|0 anuncios\b)|^ninguna activa\b", re.I)
RX_SIN10 = re.compile(r"^(—|-|$|ninguna|cero|0 a|ruido|sin tabla)", re.I)          # la fila no nombra ninguna página con 10+
RX_CERO_PARCIAL = re.compile(r"activ[oa]s?\s+(en\s+)?[A-Z]{2}\b|con 10")   # cero solo en algunos países: no cuenta
FUENTES = ["cazas/bandeja.md", "cazas/descartados.md", "cazas/bandeja-historico.md"]


def leer(f):
    p = R / f
    return p.read_text(encoding="utf-8") if p.exists() else ""


def tarjetas():
    """(sección, cabecera, texto completo) de cada tarjeta 🎯 de la bandeja."""
    seccion, actual, out = "", None, []
    for l in leer("cazas/bandeja.md").splitlines():
        if l.startswith("## ") or l.startswith("<!--") or l.startswith("**Señales del día") or \
           (l.startswith("### ") and not l.startswith("### 🎯")):
            if actual: out.append(actual); actual = None
            if l.startswith("## "): seccion = l[3:].split("(")[0].strip()
        elif l.startswith("### 🎯"):
            if actual: out.append(actual)
            actual = [seccion, l, l + "\n"]
        elif actual:
            actual[2] += l + "\n"
    if actual: out.append(actual)
    return out


def campos(cab):
    p = cab[5:].split(" · ")
    slug = next((x.strip("` ") for x in p if x.strip().startswith("`")), "?")
    fecha = next((x.strip() for x in p if RX_FECHA.fullmatch(x.strip())), "?")
    quien = p[0].split(" — ")[-1].strip() if " — " in p[0] else p[0].strip()
    return fecha, p[-1].strip(), quien, slug


def bandeja():
    n = 0
    for sec, cab, txt in tarjetas():
        fecha, sesion, quien, slug = campos(cab)
        ids = [i for i, _ in collections.Counter(RX_PAGE.findall(txt)).most_common(1)]   # el anunciante de la tarjeta
        print(f'{sec} · {fecha} · {sesion} · {quien} · {ids[0] if ids else "sin page_id"} · {slug}')
        n += 1
    print(f"{n} tarjetas")


def hoy(fecha):
    d = datetime.date.fromisoformat(fecha)
    corta = f"{d.day}-{MESES[d.month - 1]}"                     # «23-nov», como en «Señales del día ES (23-nov, …)»
    txt = leer("cazas/bandeja.md").splitlines()
    out, dentro = [], False
    for l in txt:                                              # lista «Para re-contar», tal cual
        if l.startswith("### 🔎 Para re-contar"):
            dentro = True
        elif dentro and (l.startswith("### ") or l.startswith("## ")):
            break
        if dentro:
            out.append(l)
    print("\n".join(out) + "\n")
    for sec, cab, t in tarjetas():                             # tarjetas del día, completas
        if campos(cab)[0] == fecha:
            print(t.rstrip() + "\n")
    bloque = None                                              # señales del día, completas
    for l in txt + [""]:
        if l.startswith("**Señales del día"):
            if bloque: print("\n".join(bloque) + "\n")
            bloque = [l] if (corta in l or fecha in l) else None
        elif bloque is not None:
            if l.startswith("<!--") or l.startswith("### ") or l.startswith("## "):
                print("\n".join(bloque) + "\n"); bloque = None
            else:
                bloque.append(l)
    if bloque: print("\n".join(bloque))


def semillas(idioma, fecha):
    hoy_ = datetime.date.fromisoformat(fecha)
    sec1 = leer("cazas/nube/semillas.md").split("## 1.", 1)[1].split("\n## ", 1)[0]
    b = re.search(r"\*\*" + re.escape(idioma) + r"[^*]*\*\*[^\n]*\n(.*?)(?:\n\s*\n|\n\*\*)", sec1, re.S)
    if not b:
        sys.exit(f"No encontré «{idioma}» en semillas.md §1. Idiomas: " + ", ".join(re.findall(r"\*\*([^*(]+?) \(", sec1)))
    huellas = re.findall(r"`([^`]+)`", b.group(1))
    # (fecha o None, texto en minúsculas) de cada lugar donde una keyword queda registrada como usada
    registros, ceros, con10 = [], set(), {}
    for l in leer("cazas/semillas-usadas.md").splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) >= 5 and RX_FECHA.fullmatch(c[0]):
            registros.append((c[0], (c[3] + " | " + c[4]).lower()))
            if len(c) >= 6:
                k = (c[3].strip("`").lower(), c[0])
                con10[k] = con10.get(k, False) or not RX_SIN10.search(c[5])
            if len(c) >= 6 and RX_CERO.search(c[5]) and not RX_CERO_PARCIAL.search(c[5]):
                ceros.add(c[3].strip("`").lower())
    for l in leer("cazas/cola.md").splitlines():
        m = [d for d in RX_FECHA.findall(l) if d <= fecha]        # las fechas futuras de la cola son agenda, no uso
        registros.append((max(m) if m else None, l.lower()))
    for f in sorted((R / "RAW/cazas-auto").glob("*.md")):
        m = RX_FECHA.match(f.name)
        registros.append((m.group(0) if m else None, f.read_text(encoding="utf-8").lower()))
    no_vuelven = [h for h in huellas if h.lower() in ceros]
    huellas = [h for h in huellas if h.lower() not in ceros]
    nunca, viejas, sin_fecha, frenadas = [], [], [], []
    for h in huellas:
        fechas = [d for d, t in registros if h.lower() in t]
        if not fechas:
            nunca.append(h)
        elif any(d is None for d in fechas) and not [d for d in fechas if d]:
            sin_fecha.append(h)
        else:
            u = max(d for d in fechas if d)
            plazo = PLAZO_KW if con10.get((h.lower(), u), True) else PLAZO_SIN10   # sin fila propia: 15, por las dudas
            libre = datetime.date.fromisoformat(u) + datetime.timedelta(plazo) <= hoy_
            (viejas if libre else frenadas).append((h, u))
    viejas.sort(key=lambda x: x[1])
    print(f"{idioma}: {len(huellas) + len(no_vuelven)} huellas · al {fecha}")
    print("1. Nunca usadas:", " · ".join(nunca) or "—")
    print("2. Usadas, plazo cumplido ({} o {} días):".format(PLAZO_KW, PLAZO_SIN10), " · ".join(f"{h} ({u})" for h, u in viejas) or "—")
    print("3. Usadas, sin fecha (solo si faltan):", " · ".join(sin_fecha) or "—")
    print("No usar todavía:", " · ".join(f"{h} ({u})" for h, u in frenadas) or "—")
    print("No vuelven (dieron cero):", " · ".join(no_vuelven) or "—")
    if len(nunca) + len(viejas) < 10:
        print(f"AVISO: quedan {len(nunca) + len(viejas)} huellas disponibles en {idioma} -> anotarlo en log-nube.md para sumar más")


def ya_visto(terminos):
    for t in terminos:
        hits = [f"{f}:{i}: {l.strip()[:200]}" for f in FUENTES for i, l in enumerate(leer(f).splitlines(), 1)
                if t.lower() in l.lower()]
        print(f"«{t}»: " + ("no aparece" if not hits else f"{len(hits)} líneas"))
        for h in hits[:8]:
            print("  " + h)


def ids():
    print("\n".join(sorted({i for f in FUENTES for i in RX_PAGE.findall(leer(f))} |
                           {i for f in FUENTES for i in re.findall(r"`(\d{13,17})`", leer(f)) if f.endswith("descartados.md")})))


def agenda(fecha, maximo):
    """Filas vencidas de la agenda de re-conteos, sin leerla entera."""
    vencidas, futuras = [], 0
    for i, l in enumerate(leer("cazas/agenda-reconteos.md").splitlines(), 1):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) < 6 or not RX_FECHA.fullmatch(c[0]) or not c[1].lower().startswith("pendiente"):
            continue
        if c[0] <= fecha:
            vencidas.append((c[0], i, l.strip()))
        else:
            futuras += 1
    vencidas.sort()
    for _, i, l in vencidas[:maximo]:
        print(f"{i}: {l}")
    print(f"{min(len(vencidas), maximo)} para hoy · {max(len(vencidas) - maximo, 0)} vencidas quedan para la próxima corrida"
          f" · {futuras} pendientes futuras")


SESIONES = {"EN", "BR", "ES", "EU", "ESTE", "ASIA"}


def cola(sesion, fecha):
    """cola.md con la ronda filtrada por sesión y la bitácora de los últimos 7 días, con números de línea."""
    sesion = sesion.upper()
    if sesion not in SESIONES:
        sys.exit(f"sesión desconocida: {sesion} (usar {', '.join(sorted(SESIONES))})")
    desde = (datetime.date.fromisoformat(fecha) - datetime.timedelta(days=7)).isoformat()
    seccion, fuera, total = "", 0, 0
    for i, l in enumerate(leer("cazas/cola.md").splitlines(), 1):
        total += 1
        if l.startswith("## "):
            seccion = l
        fila = l.startswith("| ") and not l.startswith("|---")
        celdas = [c.strip() for c in l.strip().strip("|").split("|")] if fila else []
        if fila and seccion.startswith("## Ronda") and celdas[0] in SESIONES and celdas[0] != sesion:
            fuera += 1
            continue
        if fila and seccion.startswith("## Bitácora") and RX_FECHA.fullmatch(celdas[0]) and celdas[0] < desde:
            fuera += 1
            continue
        if fila and seccion.startswith("## Bitácora"):
            l = "| " + " | ".join(celdas[:4]) + " | …"  # fecha · sesión · modo · nodo: lo que pide la regla de 7 días
        print(f"{i}: {l}")
    print(f"--- extracto de cazas/cola.md para {sesion}: {total - fuera} de {total} líneas "
          f"(ronda de otras sesiones y bitácora anterior a {desde} afuera; para buscar algo viejo, grep)")


SKILL_FUERA = ("### 🏭 Fábrica de keywords", "## (Opcional) Arbitraje", "## Re-conteo en la PC",
               "## Scripts de tablero")


def skill():
    """SKILL.md de cazar sin las secciones de la PC."""
    saltar, nivel, fuera = False, 0, []
    for l in leer("skills/cazar/SKILL.md").splitlines():
        m = re.match(r"(#{2,3}) ", l)
        if m:
            n = len(m.group(1))
            if saltar and n <= nivel:
                saltar = False
            if not saltar and l.startswith(SKILL_FUERA):
                saltar, nivel = True, n
                fuera.append(l)
        if not saltar:
            print(l)
    print("--- extracto para la nube; secciones de la PC afuera: " + " · ".join(fuera))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    hoy_iso = datetime.date.today().isoformat()
    if not a:
        sys.exit(__doc__)
    elif a[0] == "bandeja":
        bandeja()
    elif a[0] == "hoy":
        hoy(a[1] if len(a) > 1 else hoy_iso)
    elif a[0] == "semillas" and len(a) >= 2:
        semillas(a[1], a[2] if len(a) > 2 else hoy_iso)
    elif a[0] == "ya-visto" and len(a) >= 2:
        ya_visto(a[1:])
    elif a[0] == "ids":
        ids()
    elif a[0] == "agenda":
        agenda(a[1] if len(a) > 1 else hoy_iso, int(a[2]) if len(a) > 2 else 40)
    elif a[0] == "cola" and len(a) >= 2:
        cola(a[1], a[2] if len(a) > 2 else hoy_iso)
    elif a[0] == "skill":
        skill()
    else:
        sys.exit(__doc__)
