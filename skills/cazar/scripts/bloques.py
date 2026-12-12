"""bloques.py — una regla, una fuente: copia bloques marcados a sus copias y avisa si alguna se desvió.

Cada regla vive UNA vez entre marcas en su archivo fuente:
  <!-- regla:original-vs-clon -->
  ...texto...
  <!-- /regla:original-vs-clon -->
y en cada copia van las mismas marcas (vacías la primera vez). El mapa (reglas.json) dice fuente y copias:
  {"original-vs-clon": {"fuente": "D:/.../cazar/SKILL.md",
                        "copias": ["D:/.../Cerebro/wiki/estrategias/caza-en-ads-library.md",
                                   "{NUBE}/cazas/nube/CEREBRO.md"]}}
{NUBE} se reemplaza por --nube (el clon del repo). Respeta el fin de línea (LF o CRLF) de cada copia.
Solo librería estándar.

Uso:
  python bloques.py reglas.json --check            # lista desvíos, sale con 1 si hay alguno
  python bloques.py reglas.json --aplicar          # copia fuente → copias (escribe a temporal y reemplaza)
  python bloques.py reglas.json --aplicar --nube <clon>
"""
import argparse, json, os, re, sys, tempfile


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as fh:
        return fh.read()


def bloque(texto, nombre):
    n = re.escape(nombre)
    return re.search(rf"<!-- regla:{n} -->\r?\n(.*?)<!-- /regla:{n} -->", texto, re.S)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mapa")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--nube", default="")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    mapa = json.loads(leer(a.mapa))
    problemas = 0
    for nombre, cfg in mapa.items():
        mf = bloque(leer(cfg["fuente"]), nombre)
        if not mf:
            print(f"✗ {nombre}: la fuente no tiene las marcas"); problemas += 1; continue
        fuente = mf.group(1).replace("\r\n", "\n")
        for ruta in cfg["copias"]:
            if "{NUBE}" in ruta:
                if not a.nube:
                    print(f"· {nombre}: {ruta} salteada (falta --nube)"); continue
                ruta = ruta.replace("{NUBE}", a.nube)
            txt = leer(ruta)
            mc = bloque(txt, nombre)
            if not mc:
                print(f"✗ {nombre}: {ruta} no tiene las marcas"); problemas += 1; continue
            if mc.group(1).replace("\r\n", "\n") == fuente:
                print(f"✓ {nombre}: {ruta}"); continue
            problemas += 1
            if a.aplicar:
                eol = "\r\n" if "\r\n" in txt else "\n"
                nuevo = txt[:mc.start(1)] + fuente.replace("\n", eol) + txt[mc.end(1):]
                fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(ruta)))
                with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
                    fh.write(nuevo)
                os.replace(tmp, ruta)  # nunca deja el archivo a medio escribir
                print(f"↻ {nombre}: {ruta} actualizada")
            else:
                print(f"≠ {nombre}: {ruta} difiere de la fuente")
    if a.check and problemas:
        sys.exit(1)


if __name__ == "__main__":
    main()
