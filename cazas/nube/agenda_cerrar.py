"""Cierra una fila de cazas/agenda-reconteos.md con la regla fija de veredicto y abre la siguiente.

Uso (desde la raíz del clon de cazas-nube; solo librería estándar, Python 3.8+):
  python3 cazas/nube/agenda_cerrar.py <línea> <sobrevivientes> <activos> <tandas> <hoy AAAA-MM-DD> [joven AAAA-MM-DD] [nota]
    <línea>  número de línea que dio `indice-cazas.py agenda`
    joven    fecha de inicio de la tanda activa más nueva que todavía no cumple 7 días (solo si la hay; se puede omitir)
    nota     texto corto opcional («⚠️ confirmar en la web», «SKU nuevo: …»)
Efecto: la fila pasa a «hecho <hoy>» con el resultado; si corresponde, agrega al final una fila «pendiente» con la
próxima fecha. Escribe por archivo temporal + reemplazo (nunca deja la agenda a medio escribir).
Salida (stdout): la línea lista para el bloque «🔁 Re-conteos de la nube» de la bandeja.
"""
import datetime, os, pathlib, re, sys, tempfile

AGENDA = pathlib.Path("cazas/agenda-reconteos.md")
D = datetime.date.fromisoformat


def bandera(pais):
    p = pais.strip().upper()
    return "".join(chr(0x1F1E6 + ord(c) - 65) for c in p) if len(p) == 2 and p.isalpha() else pais


def segundo(fecha, estado, antes, hoy):
    """🟡 y 🔵 se re-cuentan a los 3 y 7 días de la medición (Carlos, 2026-12-22): (próxima fecha o None, estado)."""
    if estado.startswith("pendiente 7d"):
        return None, ""                                               # ya tuvo los dos
    m = re.search(r"\d+", antes)
    if m and int(m.group()) >= 10:                                    # recién baja de 10: arranca sus dos re-conteos
        return hoy + datetime.timedelta(3), "pendiente"
    return max(fecha + datetime.timedelta(4), hoy + datetime.timedelta(1)), "pendiente 7d"   # fecha = medición + 3


def veredicto(s, a, hoy, joven):
    """Tabla de cazas/nube/prompts/reconteos.md: (emoji y texto, próxima fecha o None)."""
    if s >= 10: return "✅ sigue", hoy + datetime.timedelta(3)
    if s >= 7:  return "🟡 cerca", hoy + datetime.timedelta(3)
    if s >= 4:  return "🔵 vigilancia", hoy + datetime.timedelta(3)
    if a == 0:  return "⏹️ apagada", None
    if joven:   return "⚪ joven", max(joven + datetime.timedelta(7), hoy + datetime.timedelta(1))
    return "⚪ cae", None


def main(a):
    if len(a) < 5:
        sys.exit(__doc__)
    linea, s, act, tandas, hoy = int(a[0]), int(a[1]), int(a[2]), int(a[3]), D(a[4])
    resto = a[5:]
    joven = None
    if resto and (resto[0] == "-" or re.fullmatch(r"\d{4}-\d{2}-\d{2}", resto[0])):
        joven = D(resto[0]) if resto[0] != "-" else None
        resto = resto[1:]
    nota = " ".join(resto).strip()
    lineas = AGENDA.read_text(encoding="utf-8").split("\n")
    if not 1 <= linea <= len(lineas):
        sys.exit(f"La agenda tiene {len(lineas)} líneas; la {linea} no existe")
    c = [x.strip() for x in lineas[linea - 1].strip().strip("|").split("|")]
    if len(c) != 9 or not c[1].startswith("pendiente"):
        sys.exit(f"La línea {linea} no es una fila pendiente de 9 columnas: {lineas[linea - 1][:120]}")
    fecha, estado, quien, pid, pais, oferta, antes, _, origen = c
    v, prox = veredicto(s, act, hoy, joven)
    sig = "pendiente"
    if 4 <= s <= 9:
        prox, sig = segundo(D(fecha), estado, antes, hoy)
    ahora = f"{s} / {act} {v} · {tandas} tandas" + (f" · {nota}" if nota else "")
    lineas[linea - 1] = "| " + " | ".join([fecha, f"hecho {hoy}", quien, pid, pais, oferta, antes, ahora, origen]) + " |"
    if prox:
        nueva = "| " + " | ".join([prox.isoformat(), sig, quien, pid, pais, oferta, f"{s} / {act}", "—",
                                   f"reconteos {hoy}"]) + " |"
        while lineas and lineas[-1] == "":
            lineas.pop()
        lineas += [nueva, ""]
    fd, tmp = tempfile.mkstemp(dir=AGENDA.parent, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lineas))
    os.replace(tmp, AGENDA)
    print(f"{quien} «{oferta}» {bandera(pais)} {antes} → {s} / {act} {v} · {tandas} tandas · "
          + (f"próxima {prox.strftime('%d-%m-%y')}" if prox else "se cierra") + (f" · {nota}" if nota else ""))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
