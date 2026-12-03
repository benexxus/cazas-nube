#!/usr/bin/env python3
"""tablero.py — ranking determinista de «Candidatos vivos» y chequeo de consistencia.

  python -I tablero.py ranking [--min-usd 13] [--top 20]
  python -I tablero.py chequear

Lee Cerebro/wiki/cazas/cazas.md (tabla «Candidatos vivos»), Cerebro/index.md y las fichas de Cerebro/wiki/productos.
Raíz del cerebro: variable CEREBRO o la ruta por defecto.

Orden del ranking: score guardado ↓ · sobrevivientes del mejor país ↓ · días de la tanda más vieja ↓ · ticket USD ↓.
«① hoy» / «② hoy» marcan lo que el último conteo ya cumple aunque el score guardado sea viejo (no reordenan).
Al final lista las fichas en estado Observar que están fuera de la tabla y pasan el corte de ticket.
El cambio de moneda es fijo y tiene fecha (FX): se actualiza acá y solo acá.
Requisitos: Python 3.9+, sin dependencias.
"""
import argparse, glob, os, re, sys

RAIZ = os.environ.get('CEREBRO', r'D:\Mi Negocio\CEREBRO NEGOCIO\Cerebro')
FX_FECHA = '2026-12-03'
FX = {'USD': 1.0, 'EUR': 1.16, 'GBP': 1.33, 'CHF': 1.25, 'BRL': 0.19, 'PLN': 0.27, 'AUD': 0.65, 'JPY': 1 / 155}
N = r'(?P<n>\d+(?:[.,]\d+)?)'
MONEDAS = [
    (rf'US\$\s?{N}', 'USD'), (rf'A\$\s?{N}', 'AUD'), (rf'R\$\s?{N}', 'BRL'), (rf'CHF\s?{N}', 'CHF'),
    (rf'£\s?{N}', 'GBP'), (rf'€\s?{N}', 'EUR'), (rf'{N}\s?€', 'EUR'), (rf'{N}\s?zł', 'PLN'),
    (r'[¥￥]\s?(?P<n>\d{1,3}(?:[.,]\d{3})+|\d+)', 'JPY'),
    (rf'(?<![A-Z])\$\s?{N}', 'USD'), (rf'{N}\s?\$', 'USD'),
]


def usd(texto):
    """Primer precio del texto, en USD (el front: «9 € / 17 €» → 9 €)."""
    hallados = []
    for i, (rx, mon) in enumerate(MONEDAS):
        m = re.search(rx, texto)
        if m:
            n = m.group('n')
            n = n.replace('.', '').replace(',', '') if mon == 'JPY' else n.replace(',', '.')
            hallados.append((m.start(), i, float(n) * FX[mon]))
    return min(hallados)[2] if hallados else None


def leer(p):
    return open(p, encoding='utf-8').read()


def filas_vivas():
    sec = leer(os.path.join(RAIZ, 'wiki', 'cazas', 'cazas.md')).split('## Candidatos vivos', 1)[1]
    for l in sec.splitlines()[1:]:
        if l.startswith('#'):
            break
        if not l.startswith('|') or l.startswith('|---') or l.startswith('| #'):
            continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) < 7 or c[0].startswith('~~'):
            continue
        slug = re.search(r'\[\[([^\]]+)\]\]', c[1])
        sc = re.search(r'score\s*\**\s*(\d)\s*/\s*4', c[1], re.I)
        actual = re.split(r'\(antes', c[3])[0]
        sob = [int(a) for a, _ in re.findall(r'\*\*(\d+) / (\d+)\*\*', actual)]
        dias = re.search(r'(\d+)\s*d\b', c[4])
        yield {
            'n': c[0], 'slug': slug.group(1) if slug else c[1][:30],
            'score': int(sc.group(1)) if sc else None,
            'sob': max(sob) if sob else 0, 'paises10': sum(x >= 10 for x in sob),
            'dias': int(dias.group(1)) if dias else 0, 'usd': usd(c[5]), 'precio': c[5],
        }


def ficha(slug):
    p = os.path.join(RAIZ, 'wiki', 'productos', slug, slug + '.md')
    return leer(p) if os.path.exists(p) else None


def score_ficha(t):
    m = re.search(r'Score[^\n]*?(\d)\s*/\s*4', t)
    return int(m.group(1)) if m else None


def ranking(min_usd, top):
    filas = [f for f in filas_vivas() if f['usd'] and f['usd'] > min_usd]
    filas.sort(key=lambda f: (-(f['score'] if f['score'] is not None else -1), -f['sob'], -f['dias'], -f['usd']))
    print(f'Cambio fijo del {FX_FECHA}: ' + ' · '.join(f'{k} {v:.4g}' for k, v in FX.items() if k != 'USD'))
    print('| # | Producto | Score | Sob. (mejor país) | Países 10+ | Días | Ticket | Nota |\n|---|---|---|---|---|---|---|---|')
    for i, f in enumerate(filas[:top], 1):
        nota = ' '.join(x for x, ok in (('① hoy', f['dias'] >= 45), ('② hoy', f['sob'] >= 50)) if ok)
        sc = f"{f['score']}/4" if f['score'] is not None else 'sin score'
        print(f"| {i} | [[{f['slug']}]] | {sc} | {f['sob']} | {f['paises10']} | {f['dias']} | {f['precio']} (~US$ {f['usd']:.0f}) | {nota} |")
    print('\nFuera de la tabla (estado Observar) con ticket arriba del corte:')
    for p in sorted(glob.glob(os.path.join(RAIZ, 'wiki', 'productos', '*', '*.md'))):
        t = leer(p)
        if os.path.basename(p)[:-3] != os.path.basename(os.path.dirname(p)) or not re.search(r'^estado:\s*Observar', t, re.M):
            continue
        pr = re.search(r'^precio:\s*"?([^"\n]+)', t, re.M)
        u = usd(pr.group(1)) if pr else None
        if u and u > min_usd:
            print(f"- [[{os.path.basename(os.path.dirname(p))}]] · {pr.group(1)} (~US$ {u:.0f}) · " + (f"score {score_ficha(t)}/4" if score_ficha(t) is not None else "sin score"))


def chequear():
    idx = {}
    for m in re.finditer(r'^\|\s*(?:\S+\s+)?\[\[([^\]]+)\]\]\s*\|\s*([^|]+)\|', leer(os.path.join(RAIZ, 'index.md')), re.M):
        idx[m.group(1)] = m.group(2).split('·')[0].strip()
    problemas = 0
    for f in filas_vivas():
        t = ficha(f['slug'])
        if t is None:
            print(f"sin ficha: [[{f['slug']}]] (fila {f['n']})"); problemas += 1; continue
        sf = score_ficha(t)
        if f['score'] is not None and sf is not None and sf != f['score']:
            print(f"score distinto: [[{f['slug']}]] tabla {f['score']}/4 · ficha {sf}/4"); problemas += 1
        est = re.search(r'^estado:\s*(\S+)', t, re.M)
        if est and f['slug'] in idx and idx[f['slug']].split()[0] != est.group(1):
            print(f"estado distinto: [[{f['slug']}]] índice «{idx[f['slug']]}» · ficha «{est.group(1)}»"); problemas += 1
    print(f'{problemas} diferencias')


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('ranking')
    r.add_argument('--min-usd', type=float, default=13)
    r.add_argument('--top', type=int, default=20)
    sub.add_parser('chequear')
    a = ap.parse_args()
    if a.cmd == 'ranking':
        ranking(a.min_usd, a.top)
    else:
        chequear()
