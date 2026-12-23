"""Las 20 keywords de la corrida, sacadas de la prueba de 100 por zona (Carlos, 2026-12-23).

  python3 cazas/nube/prueba100.py EN      -> las próximas 20 sin usar, con el reparto 3 · 2 · 1 · 2 · 12
  python3 cazas/nube/prueba100.py         -> cuántas quedan por zona

Lee prueba-100.md y saltea las que ya figuran en cazas/semillas-usadas.md. No escribe nada. Solo librería estándar.
"""
import pathlib, sys

N = pathlib.Path(__file__).resolve().parent
REPARTO = {"espejo": 3, "vecino": 2, "vocabulario": 1, "operadores": 2, "exploracion": 12}


def filas(texto, columnas):
    for l in texto.splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if l.startswith("|") and len(c) >= columnas and not set(c[0]) <= set("-: "):
            yield c


usadas = {c[3].lower() for c in filas((N.parent / "semillas-usadas.md").read_text(encoding="utf-8"), 5)}
usadas |= {c[4].lower() for c in filas((N.parent / "semillas-usadas.md").read_text(encoding="utf-8"), 5)}
lista = [c for c in filas((N / "prueba-100.md").read_text(encoding="utf-8"), 5) if c[0] != "Zona"]
quedan = [c for c in lista if c[3].lower() not in usadas]

if len(sys.argv) < 2:
    for z in dict.fromkeys(c[0] for c in lista):
        print(z, sum(c[0] == z for c in quedan), "de", sum(c[0] == z for c in lista), "sin usar")
    sys.exit()

zona = [c for c in quedan if c[0] == sys.argv[1].upper()]
elegidas = [c for m, n in REPARTO.items() for c in [x for x in zona if x[1].split()[0] == m][:n]]
elegidas += [c for c in zona if c not in elegidas][: 20 - len(elegidas)]      # si un motor se agotó, completa el resto
print(f"{len(elegidas)} keywords para {sys.argv[1].upper()} · quedan {len(zona) - len(elegidas)} después de esta corrida")
if not elegidas:
    print("Prueba terminada: seguir con el armado normal de la Etapa 1.")
for c in elegidas:
    print(" · ".join(c[1:]))
