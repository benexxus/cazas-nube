"""control_bandeja.py — control antes de subir una caza (Carlos, 2026-12-26: «Corregí todo lo que necesitamos para mejorar»).

Revisa lo que escribió HOY una zona en cazas/bandeja.md y frena el commit si encuentra:
  1. una tarjeta sin línea «Landing:» con un link;
  2. un link de WhatsApp, Messenger, LINE o KakaoTalk en una tarjeta o en una señal (eso es [gate: WhatsApp]);
  3. una señal «cerca» sin landing al lado (ni dominio ni «sin partir por oferta» ni [gate: …]).

Uso:  python3 cazas/nube/control_bandeja.py <ZONA> [AAAA-MM-DD]
      ZONA = EN · BR · ES · EU · ESTE · ASIA. La fecha, por defecto, es hoy en Europe/Madrid.
Sale con 0 si está todo bien y con 1 si hay algo que corregir (lista cada caso con su línea).
Solo librería estándar. No escribe nada.
"""
import re, sys, datetime

MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
MENSAJERIA = re.compile(r"(wa\.me/|api\.whatsapp\.com|whatsapp\.com/send|chat\.whatsapp|m\.me/|line\.me/|lin\.ee/|pf\.kakao\.com|open\.kakao\.com)", re.I)
DOMINIO = re.compile(r"\b[a-z0-9][a-z0-9-]*(\.[a-z0-9-]+)*\.(com|net|org|app|online|site|store|shop|click|io|co|me|info|digital|ar|br|mx|es|it|fr|de|ch|be|pl|ro|cz|hu|jp|kr|tw|uk|au|ca|pt|nl|at)\b", re.I)
SIN_PARTIR = re.compile(r"sin partir por oferta|\[gate:", re.I)
CERCA = re.compile(r"\bcerca\b(?! de nada)", re.I)


def hoy_madrid():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("Europe/Madrid")).date()
    except Exception:
        return datetime.date.today()


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    zona = sys.argv[1].upper()
    fecha = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else hoy_madrid()
    iso = fecha.isoformat()
    corta = f"{fecha.day:02d}-{MESES[fecha.month - 1]}"          # 26-dic
    with open("cazas/bandeja.md", encoding="utf-8") as fh:
        lineas = fh.read().split("\n")

    problemas = []
    i = 0
    while i < len(lineas):
        l = lineas[i]
        # Tarjeta de hoy de esta zona: «### 🎯 … · 2026-12-26 · sesión EU»
        if l.startswith("### ") and iso in l and re.search(rf"sesión {zona}\b", l):
            bloque = [(i, l)]
            j = i + 1
            while j < len(lineas) and lineas[j].strip() and not lineas[j].startswith("### ") and not lineas[j].startswith("**Señales"):
                bloque.append((j, lineas[j])); j += 1
            titulo = l[4:90]
            landing = [t for _, t in bloque if re.search(r"\*\*Landing:?\*\*", t)]
            if not landing or not (DOMINIO.search(landing[0]) or "http" in landing[0]):
                problemas.append(f"línea {i + 1}: tarjeta sin «Landing:» con link → {titulo}")
            for n, t in bloque:
                if MENSAJERIA.search(t):
                    problemas.append(f"línea {n + 1}: link de mensajería en una tarjeta → es [gate: WhatsApp], no tarjeta")
            i = j; continue
        # Señales de hoy de esta zona: «**Señales del día EU 2026-12-26**» o «**Señales del día BR (26-dic…»
        if l.startswith("**Señales del día") and re.search(rf"\b{zona}\b", l) and (iso in l or corta in l):
            j = i + 1
            while j < len(lineas) and lineas[j].strip() and not lineas[j].startswith("### ") and not lineas[j].startswith("**Señales"):
                t = lineas[j]
                if MENSAJERIA.search(t) and not re.search(r"\[gate:\s*WhatsApp", t, re.I):
                    problemas.append(f"línea {j + 1}: señal con link de mensajería sin [gate: WhatsApp]")
                if CERCA.search(t) and not (DOMINIO.search(t) or SIN_PARTIR.search(t)):
                    problemas.append(f"línea {j + 1}: señal «cerca» sin landing (dominio, «sin partir por oferta» o [gate: …]) → {t[:90]}")
                j += 1
            i = j; continue
        i += 1

    if problemas:
        print(f"✗ control de la bandeja {zona} {iso}: {len(problemas)} para corregir")
        for p in problemas:
            print("  · " + p)
        sys.exit(1)
    print(f"✓ control de la bandeja {zona} {iso}: sin problemas")


if __name__ == "__main__":
    main()
