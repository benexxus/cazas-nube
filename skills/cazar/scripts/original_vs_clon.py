"""original_vs_clon.py — veredicto determinista original / clon con la regla del 12-12.

Entrada: uno o más JSON guardados de ads_library_search (lista de anuncios o {"data": [...]}),
la página del candidato, el país y la fecha de hoy. --mismo agrupa page_ids del mismo operador
(pie, email, dominio o checkout: eso lo decide quien mira; el script no lo adivina).
Salida: tabla por operador (anuncio más viejo, sobrevivientes 7+ días en el país) y la línea
para la tarjeta. Solo librería estándar.

Uso:
  python original_vs_clon.py busqueda.json --candidato 123 --pais US --hoy 2026-12-12 \
         [--mismo 123,456] [--mismo 789,790]
"""
import argparse, json, sys
from collections import defaultdict
from datetime import date

VARA_DIAS, EMPATE_DIAS = 7, 14


def fecha(ad):
    # reloj de entrega primero (regla de los dos relojes); si falta, el de creación
    f = ad.get("ad_delivery_start_time") or ad.get("ad_creation_time") or ""
    return date.fromisoformat(f[:10]) if f else None


def paises(ad):
    p = ad.get("reached_countries") or ad.get("countries") or ad.get("target_locations") or []
    return {x if isinstance(x, str) else x.get("country", "") for x in p}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json", nargs="+")
    ap.add_argument("--candidato", required=True)
    ap.add_argument("--pais", required=True)
    ap.add_argument("--hoy", required=True)
    ap.add_argument("--mismo", action="append", default=[])
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    tope = False
    hoy = date.fromisoformat(a.hoy)

    operador = {}
    for g in a.mismo:
        ids = [x.strip() for x in g.split(",") if x.strip()]
        for i in ids:
            operador[i] = ids[0]

    vistos, ops = set(), defaultdict(lambda: {"nombres": set(), "viejo": None, "sob": 0, "n": 0})
    for ruta in a.json:
        datos = json.load(open(ruta, encoding="utf-8"))
        ads = datos.get("data", datos) if isinstance(datos, dict) else datos
        tope = tope or len(ads) >= 50
        for ad in ads:
            if ad.get("id") in vistos:
                continue  # cada anuncio cuenta una vez
            vistos.add(ad.get("id"))
            pid = str(ad.get("page_id", ""))
            op = ops[operador.get(pid, pid)]
            op["nombres"].add(ad.get("page_name", pid))
            op["n"] += 1
            f = fecha(ad)
            if f and (op["viejo"] is None or f < op["viejo"]):
                op["viejo"] = f
            ps = paises(ad)
            activo = not ad.get("ad_delivery_stop_time")  # con ALL vienen apagados: no sobreviven
            if activo and f and (hoy - f).days >= VARA_DIAS and (not ps or a.pais in ps):
                op["sob"] += 1

    cand = operador.get(a.candidato, a.candidato)
    if cand not in ops:
        raise SystemExit(f"El candidato {a.candidato} no aparece en la búsqueda: buscá con otro nombre.")
    con_fecha = [k for k in ops if ops[k]["viejo"]]
    if len(ops) == 1:
        linea = "Original, sin clones"
    elif not con_fecha:
        linea = "Clon: por verificar (sin fechas)"
    else:
        # manda la fecha más vieja; a menos de 14 días, más sobrevivientes
        primero = min(con_fecha, key=lambda k: ops[k]["viejo"])
        cerca = [k for k in con_fecha
                 if (ops[k]["viejo"] - ops[primero]["viejo"]).days < EMPATE_DIAS]
        orig = max(cerca, key=lambda k: (ops[k]["sob"], -ops[k]["viejo"].toordinal()))
        nombre = " / ".join(sorted(ops[orig]["nombres"]))
        linea = ("Original" if orig == cand
                 else f"Clon de {nombre} (original desde {ops[orig]['viejo'].strftime('%d-%m-%y')})")

    print("| Operador | Páginas | Anuncios | Más viejo | Sob. 7+ días en " + a.pais + " |")
    print("|---|---|---|---|---|")
    for k, o in sorted(ops.items(), key=lambda kv: kv[1]["viejo"] or date.max):
        marca = " ← candidato" if k == cand else ""
        viejo = o["viejo"].strftime("%d-%m-%y") if o["viejo"] else "—"
        print(f"| {k}{marca} | {' / '.join(sorted(o['nombres']))} | {o['n']} | {viejo} | {o['sob']} |")
    if tope:
        linea += " · ⚠️ una búsqueda llegó al tope de 50: los números son piso"
    print("\n" + linea)


if __name__ == "__main__":
    main()
