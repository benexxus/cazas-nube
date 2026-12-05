# ES · sáb 2026-12-05 · B perforar `contabilidad-cuadernos` + embudo 20 keywords en 5 motores

Países: CO MX ES CL PE. Reloj de corte de sobrevivientes: creación ≤ 2026-11-28 (epoch 1795827931). Hora de la corrida: 02:04 Europe/Madrid.

## Embudo
- Etapa 1: 20 keywords, 2 subagentes Sonnet (ambos con tabla completa). Espejo 3 (`mapas mentales francés|alemán|italiano`), vecino 2 (`cuaderno contable`, `kit contable`; nodo `contabilidad-cuadernos`), vocabulario 1 (`mapas visuales`), operadores 2 (`impultienda mapas`, `quicklyguide fichas` = cero con ALL), exploración 12 (fábrica: `bitácora de mantenimiento`, `cría de conejos`, `disciplina positiva`, `negocio de limpieza`, `abrir cafetería`, `llamadas en frío` · huellas: `$199 MXN`, `S/ 29.90` · molde × tema: `microblading`, `extensiones de pestañas` · momentos: `primer departamento`, `cambio de carrera`).
- Ronda de operadores (5): Digi Aprende PE 20 / 20, `[gate: WhatsApp]` confirmado por snapshot (`api.whatsapp.com`, «Envíanos un mensaje por WhatsApp»); Fichas Foto Pro CO 0 / 8 (todo del 12-03); Bienestar Emocional CO 0 / 48 (tanda nueva 12-01 a 12-04, la anterior apagada); Sienna Morel CO 15 / 27; Mente Académica CO ≥ 50 / 319 (tope, sin título nuevo).
- Etapa 2: 9 pasos rápidos por `page_ids` + 3 cortes (`315 mapas` PE, `+500 mapas` ES, `Contabilidad` MX) + 4 `firecrawl_scrape` de snapshot + 3 de landing.

## Páginas verificadas (cohorte / activos por país)
| Página | page_id | Países en tablas | Conteo | Veredicto |
|---|---|---|---|---|
| Italiano de un Vistazo | `1193896877134389` | ES, CO, MX, CL | ES 25 / 28 (corte `+500 mapas`); CL 11, CO 7, MX 2 ads sin contar | pasa → tarjeta |
| Alice Gomez (Italiano en Mapas) | `105794985306240` | PE, CO, MX, ES, CL | PE ≥ 18 (50 visibles, 55 est., corte `315 mapas`); CO 27, MX 26, ES 25, CL 20 sin cortar | pasa → tarjeta (landing no abrió) |
| Mapas de Fluidez | `1245700741952766` | CO, MX, ES, CL, PE | CO 20 / 20; MX 3-4, ES 3-5, CL 3-5, PE 3-5 | pasa → tarjeta |
| OctoMaps | `1156329057570447` | CO, MX, ES, CL, PE | CO 9 / 11 | cerca |
| Recursos Digitales | `1233128043210260` | CO, MX, ES, CL, PE | CO ≈ 38 / 48 | pasa conteo; Filtro A por verificar (sección «Quién soy», Paula) → señal |
| EduMática | `1241197575751571` | MX | MX 0 / 15 en Contabilidad; 258 activos, 50 visibles todos 12-03/04 | `<4`, posible local |
| Vip Resources | `1449293498258080` | PE | PE 0 / 7 | `<4` |
| Vida Práctica | `1472534742604591` | CO MX CL PE | CO 1 / 3 | `<4` |
| Elaris | `103196579539164` | MX | portafolio de 5 verticales sin relación | ignorada |
| Digi Aprende | `308598599011471` | PE | 20 / 20 | `[gate: WhatsApp]` |

## ALL
No se corrió `ALL` sobre los candidatos (límite de créditos Firecrawl y de tiempo): queda para el re-conteo del 12-08.

## Cosecha (lo que no pasa)
- Ola de «idiomas en mapas» en hispano: Alice Gomez, Italiano de un Vistazo, Italiano Claro (597 mapas con audio), To Be Simple (600 mapas A1–C2, impultienda, US$), Sienna Morel, Mapas de Fluidez, Elaris (alemán ilustrado), BookTutory (ES, francés A1–C2 + 300 mapas, 9,90 €, 1 ad). Los ganadores comparten gancho: «+300/500 mapas», bonos y «pago único».
- Hueco: `cría de conejos`, `abrir cafetería`, `primer departamento`, `llamadas en frío`, `S/ 29.90`, `quicklyguide fichas` = sin infoproducto en los 5 países (keyword exacta).
- Contabilidad: ángulo «propuesta lista para contadoras» (Canva, US$ 14,99); ancla de precio contador ES/LATAM US$ 15-30; avatar contadora/prestadora de servicios. Contabilidad Fácil Colombia = WhatsApp; Aprende con Guias Profesionales = AprendIA (WhatsApp).

## Problemas técnicos
- `firecrawl_scrape` timeout en `italianoenmapas.online` (dos veces) y un fallo transitorio de `ads_library_search` (EduMática, corte `Contabilidad 1°`); créditos de Firecrawl bajos (aviso). Subagente lote 1: fallo transitorio en `bitácora de mantenimiento` MX, repetido OK.
