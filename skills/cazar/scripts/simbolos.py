#!/usr/bin/env python3
"""simbolos.py — cambia símbolos de la leyenda en todo lo vivo, nunca en la evidencia.

Nunca toca RAW/, log.md ni .git. Sin --aplicar solo simula (archivo por archivo, cuántos cambios).
Los pares se aplican a la vez, así que sirve para intercambiar dos símbolos.

Uso:
  python -I simbolos.py --map "🟠=🟡,🟡=🟠" --proteger "amarillo 🟡" RAIZ [RAIZ...]            (simula)
  python -I simbolos.py --map "❌=🚫" --contexto "\\s*\\**\\s*(\\[?gate|WhatsApp|LINE|«?local|marca personal|físico)" --aplicar RAIZ

Raíces habituales: Cerebro/wiki · Cerebro/index.md · Cerebro/CLAUDE.md · .claude/skills/cazar · la carpeta de memoria
· el clon de benexxus/cazas-nube (con nube-sync.sh). Después: actualizar wiki/estrategias/leyenda.md y una línea en log.md.
Requisitos: Python 3.9+, sin dependencias.
"""
import argparse, os, re, tempfile

EXCLUIR_DIR = {'RAW', '.git', 'node_modules'}
EXCLUIR_ARCH = {'log.md'}


def archivos(raices):
    for r in raices:
        if os.path.isfile(r):
            yield r
            continue
        for d, ds, fs in os.walk(r):
            ds[:] = [x for x in ds if x not in EXCLUIR_DIR]
            for f in fs:
                if f.endswith('.md') and f not in EXCLUIR_ARCH:
                    yield os.path.join(d, f)


def main():
    try:
        import sys; sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument('--map', required=True, help='pares a=b separados por coma; se aplican a la vez (permite intercambios)')
    ap.add_argument('--contexto', help='regex que debe seguir al símbolo para cambiarlo (lookahead)')
    ap.add_argument('--proteger', action='append', default=[], help='texto literal que no se toca (citas)')
    ap.add_argument('--aplicar', action='store_true', help='sin esto, solo simula')
    ap.add_argument('raices', nargs='+')
    a = ap.parse_args()
    pares = dict(p.split('=', 1) for p in a.map.split(','))
    patron = '(' + '|'.join(map(re.escape, sorted(pares, key=len, reverse=True))) + ')'
    if a.contexto:
        patron += f'(?={a.contexto})'
    rx = re.compile(patron)
    total = 0
    for p in archivos(a.raices):
        s = open(p, encoding='utf-8').read()
        prot = {f'\x00{i}\x00': t for i, t in enumerate(a.proteger)}
        t = s
        for k, v in prot.items():
            t = t.replace(v, k)
        n, c = rx.subn(lambda m: pares[m.group(1)], t)
        for k, v in prot.items():
            n = n.replace(k, v)
        if not c:
            continue
        total += c
        print(f'{c:4d}  {p}')
        if a.aplicar:
            fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), suffix='.tmp')
            with os.fdopen(fd, 'w', encoding='utf-8', newline='') as f:
                f.write(n)
            os.replace(tmp, p)
    print(('aplicado: ' if a.aplicar else 'simulado (agregá --aplicar): ') + f'{total} cambios')


if __name__ == '__main__':
    main()
