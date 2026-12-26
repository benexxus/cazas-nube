# ESTE · 2026-12-26 (sábado) · Modo A huella · embudo de 20 keywords en 5 motores

Resultado: 1 tarjeta (Impulso Digital 🇷🇴 11 / 24, ⚠️ posible relanzamiento) + señales. Conector Meta y Firecrawl funcionaron; sin fallas técnicas.

## Embudo
Keywords barridas (20, cada una solo en el país de su idioma, 1 búsqueda ACTIVE limit 50; 2 subagentes Sonnet de 10 búsquedas, ambos devolvieron tabla):
- espejo (3): excel în imagini RO · excel w obrazkach PL (cero activo) · farmakologie v obrázcích CZ (cero activo)
- vecino (2): fizjoterapia w obrazkach PL · ápolás képekben HU (cero activo)
- vocabulario (1): w obrazkach PL
- operadores (2): mapylekcji PL · czytamirysuje PL (ambas = Marta Kamińska, ya con tarjeta 12-25)
- exploración-huella (8, lista única): caiet de exerciții, ghid ilustrat, ghid pdf, hărți mentale, descărcare imediată (RO) · natychmiastowy dostęp (PL) · pdf útmutató, feladatlapok (HU)
- exploración-molde (2): deviz renovare RO · kalkulace rekonstrukce CZ (solo servicios)
- exploración-momento (2): první byt checklist CZ · lakásvásárlás ellenőrzőlista HU (cero activo)
Páginas salidas del barrido: ~60; 25 revisadas contra el repo (`grep` por page_id): 14 ya vistas, 11 nuevas. Verificadas en paso rápido: Digital Corner, Impulso Digital, Digital As, Clear Guides, Recursos descargables, Kati néni, SuperPack Ready, Nuvora Edu (0 activos), Pagina de Nursing, WITS Market (10 páginas con las del paso completo).

## Ronda de operadores (Etapa 0)
Emocjonalna Równowaga PL 50 visibles (tope) sin SKU nuevo · Edu Digital HU 4 activos con 3 SKUs nuevos en español · Fenix Library lote masivo 12-24/25 · Lunara CZ 5 / 9 · Janet Woolsley PL 29 / 31, SKU «Każdy lek na jednej karcie». Ninguno con título nuevo de 10+.

## Paso rápido / completo (cohorte = creados ≥ 7 d, API)
| Página | País | cohorte / activos | Veredicto |
|---|---|---|---|
| Impulso Digital `1339782509218557` | RO | 11 / 24 (oferta Hărțile Asistentului Medical; 3 títulos, 1 landing) | **pasa** → tarjeta |
| Clear Guides `1510383748814586` | HU | ESP32 6 / 43 · «2027-es változások» 5 · 3000 lézeres 2 | vigilancia |
| Kati néni `1579793158544837` | HU | 4 / 10 | vigilancia |
| Lunara `1477176142147581` | CZ | 5 / 9 | vigilancia |
| SuperPack Ready `1334171523109137` | HU | 0 / 14 (lote 12-20 cumple 7 d el 12-27) | <4 |
| Digital Corner `1358074294058687` | RO (solo en tablas RO/HU) | 0 / 50 visibles (lote 12-23+, portafolio multi-vertical y multi-idioma) | <4 |
| Digital As `1190752770782076` | RO | 0 / 12 | <4 |
| Recursos descargables `217954814743549` | PL | 0 / 8 | <4 |
| Pagina de Nursing `340055433511635` | RO | ofertas sueltas de 1-2 ads, mezcla con producto físico | <4 |
| WITS Market Co. `1341964192331095` | RO | 0 / 6 | <4 |
| Nuvora Edu `1425141400682113` | CZ | 0 activos (ALL 4 ads 12-04) | no verificada |
| Fenix Library `1455853117614278` | HU RO | 0 con 7+ d en 50 y 41 visibles | recontar +3 d |
Todas las páginas con solo un país en tablas: solo apareció en el país indicado.

## Impulso Digital (tarjeta)
Ads 12-06 (1), 12-15 (10: 6 «300 de hărți mentale de asistent medical», 3 «Toată materia pe hărți, fără tocit», 1 «pentru concurs»), 12-25 (8 nuevos «pentru asistenți medicali», relanzamiento ≈ 73 %), 12-25 (6 en inglés → `math-detectives.impultienda.ar`, otro SKU, 0 con 7+ d salvo 1 de 7,0 d). Snapshots `4234463570017014` y `1513471024008523` (Firecrawl, solo links) llevan a la misma landing. Landing: 300 mapas en 6 módulos + traseu pe examen (89 lei) + 4 bonos; 79 lei tachado 994; checkout `/checkout`; PDF por email; garantía 30 d; soporte `equipo.soporte.digital77@gmail.com`; sin About ni redes en el pie; sin WhatsApp. Local: rutas de examen rumanas, pero molde enfermería-mapas se vende afuera → clasifica. Original vs clon: por verificar. No es el Impulso Digital descartado (`561844597003885`, Home Repair Notebook), pero comparte nombre de operador.

## Cosecha de lo que no pasó
- Hueco de formato: PLC ilustrado (Clear Guides HU, Recursos descargables PL CZ, Fenix) · planner escolar semanal imprimible HU (Kati néni).
- `kalkulace rekonstrukce`, `deviz renovare`: solo servicios. `první byt checklist`: checklist de auto, sin producto.
- Excluidos ignorados: Gyakorlati Útmutatók HU (actividades para mayores), Neurorendszer HU (neurokids), Elevify (descartada).
- Ruido de `w obrazkach` PL: ~20 supermercados Intermarché («obrazki»).

## Cobertura
20 keywords · 1 país por keyword · 2 subagentes (13 y 16 llamadas) · 5 operadores · 10 páginas pasadas por paso rápido · 1 verificada con Firecrawl (snapshots + landing + pie).
