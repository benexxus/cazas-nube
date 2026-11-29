# Caza EN · 2026-11-29 (dom) · lint de la cola + embudo solo con semillas

Sesión EN (US, GB, CA, AU). Hora de corte: 29-nov ≈ 01:10-02:00 Europe/Madrid. Reloj de sobrevivientes: `ad_creation_time` ≤ 22-nov 00:00 UTC (≥ 7 d). Evidencia: API; Firecrawl para 1 snapshot + 1 landing de la tarjeta y 1 snapshot + 1 landing del descarte por gate.

## Lint de la cola (EN)
- Ningún nodo EN lleva > 30 días sin tocar (la cola nació el 20-nov). Nodos EN vigentes: `idiomas/mapas-visuales` (🟡, última medida 11-28, re-conteo 12-01), `exámenes-certificaciones/guias-ilustradas` (re-conteo 11-27 vencido, lo toca el modo B), `ediciones-profesionales-multi-tema` (vencido 11-27/11-28), `finanzas-personales/planillas` (re-conteo 11-29: Ultimate Budget Planner US **28 / 28**, cumplido), `diy-planos-construccion-pdf` (11-27 vencido; 12-01), `salud/neurologia-visual-estudio` (sin fecha). Quedan para el modo B del martes: guias-ilustradas, ediciones-profesionales y neurologia-visual.
- `herencia-y-papeles` (profundo, EN EU ESTE): **My Executor Kit AU pasa** → el nodo gana una pista nueva en 🇦🇺 🇨🇦 🇺🇸.

## Ronda de operadores (Etapa 0, 5 consultas, US)
| Operador | page_id | Resultado |
|---|---|---|
| Ultimate Budget Planner | `485276957995076` | 28 activos, 28 / 28 con 7+ d (títulos conocidos: Debt Snowball, Ultimate Budget Planner) |
| Digital books | `1324311660754895` | 50 visibles (161 est.), solo NEUROMAP y FARMSTEAD; sin SKU nuevo |
| Labdigital | `1332998043219880` | 50 visibles (357 est.); **SKUs nuevos:** HOME CARE ATLAS Dementia (6 act., 26-nov), «From Scattered Notes to a Clear Plan» (6, 28-nov); CONTAINER HOME 9 y GLAMPING 10 (< 7 d); (THE SCREEN-FREE BIBLE YEAR: nicho religioso, ignorado) |
| Creativo Digital | `1291119130753272` | 50 visibles (122 est.), 0 sobrev.; SKUs nuevos: 30 farm & ranch welding builds (~20 act., 27-nov), furniture (3-6), power hammer/forging press |
| Fluent Maps | `1291488517375234` | 12 activos, 12 / 12, un solo gancho |

## Embudo (Etapa 1): 40 keywords, 4 subagentes Haiku × 10 × US GB CA AU
- Huellas (25): just $19 · only $37 · £12 today · $19 AUD · $19 CAD (nunca usadas) + spreadsheet template · payhip · printable planner · stan store · systeme io · starter kit · toolkit pdf · instant access · emailed instantly · gumroad · etsy digital · video course · 30-day plan · printable journal · only $7 · only $9 · just $17 · $27 today · £9 today · £17 only.
- Molde × tema (15): backyard chickens in pictures · homesteading mind maps · edible plants identification · tree identification · SQL mind maps · Power BI templates · ChatGPT prompts accountants · contractor estimate templates · executor kit · divorce kit · moving abroad kit · microblading templates · self employed taxes · CNA practice questions · ASVAB mind maps.
- Resultado por lote: los 4 devolvieron tabla (los lotes 2 y 3 con filas incompletas: «only $7» US y «£9 today/£17 only» sin tallar; lo que faltó no se repitió con Sonnet porque ninguna de esas keywords es de las que traen ofertas de bajo ticket en 2026-11: son números de precio, ruido de gimnasios, retail y Black Friday). Ceros con `ALL`: homesteading mind maps (0 / 0 en los 4 países), ASVAB mind maps (0 / 0), SQL mind maps (solo con `ALL`, 5 páginas viejas).
- Trampas nuevas: `just $19` / `only $37` / `£12 today` / `$19 AUD` / `$19 CAD` = retail, gimnasios y Black Friday; `divorce kit` / `moving abroad kit` = short-dramas y novelas; `self employed taxes` = contadores, hipotecas y apps; `CNA practice questions` = academias, apps y ads viejos con `ALL`; `executor kit` trae LEGO («Executor Super Star Destroyer») pero también el nicho útil.

## Etapa 2 — páginas verificadas (10 + operadores)
| # | Página | page_id | País | Cohorte / activos | Veredicto |
|---|---|---|---|---|---|
| 1 | **My Executor Kit** | `1326483037224023` | AU | **12 / 14** (`ALL` = 14); CA 4 act. (más viejo 17-nov, < 10), US 3 act. (≥ 23-nov, 0) | **pasa → tarjeta** |
| 2 | Afterpath | `1016389298235387` | US | 8 / 24 (9 más cumplen 7 d el 30-nov) | cerca |
| 3 | Tonic Site Shop | `302255036552164` | GB | 8 / 28 | cerca (Filtro D dudoso: plantillas Showit) |
| 4 | Soul Made Press | `290857440783698` | US | 10 / 38 total; por oferta Tarot 4 · Witchy Planner 3 · Witchy Resources 2 · Halloween 1 | vigilancia |
| 5 | The Lost Book of Herbal Remedies | `164720644174464` | US | ≥ 12 / 50 (tope) | `[gate: marca personal]`: Nicole Apelian, VSL en Wistia, checkout Digistore24; `herbalgardenkit.com` vende semillas |
| 6 | Infograpia | `867475056932652` | US | 0 / 40 (todos del 26-nov) | `[<4]` (tanda nueva) |
| 7 | I'm a Planner | `176055255599362` | US | 0 / 6 | `[<4]` |
| 8 | Smart Capsule | `782705728270652` | GB | 0 / 17 | `[<4]` |
| 9 | Hannah Brooks | `1216396478231703` | US | 0 / 8 | `[<4]` |
| 10 | High Vibe Guides | `1184481144755962` | GB | 0 / 2 | `[<4]` |
| — | The Estate Kit | `1215301468337012` | AU | 8 / 8, solo anuncios de jul-ago | posible zombi, no pasa |
Páginas ya conocidas en las tablas (no se re-cuentan acá): Business Explained, Download Studio, Business Toolkit, Music Solved, Studio Facile, FemBooks, My Estate Kit GB.
Países donde apareció cada página: My Executor Kit → AU (14), CA (4), US (3), GB 0; Afterpath → solo US; Tonic Site Shop → GB (8 en tabla) y US; Soul Made Press → solo US; Infograpia → US, GB, CA, AU (misma tanda); I'm a Planner → US, GB, CA, AU; Hannah Brooks → US, GB, CA, AU; Smart Capsule → solo GB; High Vibe Guides → GB, US.

## My Executor Kit (tarjeta) — gate
- Landing `myexecutorkit.store` (Shopify) abierta con Firecrawl: PDF por email («digital product delivered by email»), 3 niveles A$ 55 / 80 (tachado 160) / 135 (tachado 270), productos sueltos A$ 28 y A$ 21, garantía 30 d, soporte humano por email (sin WhatsApp), checkout propio. Sin persona ni redes: marca de producto.
- Snapshot (ad `1450136996635166`) abierto con Firecrawl: los ads USA hablan con un «Mark» y un funeral director de relato (copy de VSL escrita, no una persona real con nombre); landing USA `myexecutorkitusa.store` no abierta.
- Dónde ya se probó y falló: ninguna oferta apagada (`ALL` = `ACTIVE`).
- Molde: My Estate Kit GB (cazado), Kept Life Admin AU, Estate Kit CA, The Living Trust Guide US y Afterpath US.

## Altas a la cola
- Ninguna nueva (todo cae en `herencia-y-papeles`, `diy-planos-construccion-pdf`, `idiomas/mapas-visuales` o `finanzas-personales/planillas`). Esotérico/tarot (Soul Made Press): no se da de alta (cae cerca de «religioso»).

## Cobertura
40 keywords × 4 países = 160 llamadas de barrido (más ≈ 20 con `ALL` por ceros); 5 consultas de ronda; 12 pasos rápidos/completos (`page_ids` + país); 1 consulta `ALL`; 4 `firecrawl_scrape` (2 snapshots, 2 landings).
