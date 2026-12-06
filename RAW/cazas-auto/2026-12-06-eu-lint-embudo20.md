# EU 2026-12-06 (dom) — lint de la cola + embudo 20 keywords en 5 motores

## Lint de la cola EU
- Nodos EU sin tocar > 30 días: `profesiones/examenes-y-oposiciones` (superficial, EU concorsi IT 11-20; hoy se tocó con `concorso OSS`: Futuri OSS 6, Martina Rossi 2, ninguno con 4+), `idiomas` (superficial; hoy `yoga anatomie atlas` / `cartes mentales portugais` solo con ALL). 🟠 vencidos de EU: ninguno (el único 🟠 vencido, `idiomas/mapas-visuales`, es de EN y ya lo trató EN).
- Re-mediciones EU vencidas: PhysioAtlas DE 0 activos (apagada), Didactalab FR 0 (apagada): siguen apagadas.
- Nodo nuevo: `infancia/planning-asistentes-maternales` (`virgen`).

## Embudo (Etapa 1 por motor)
| Motor | Keywords | Resultado |
|---|---|---|
| Espejo (3) | `yoga anatomie atlas` NL BE · `cartes mentales portugais` FR BE CH · `schede terapia psicologi` IT CH | 0 activos en NL BE (solo ALL, apagados); 0 activos FR BE CH (Cartes de Fluidité 5 ads de ago.); IT 1 ad, CH solo ALL |
| Vecino (2) | `concorso OSS` IT CH · `concours aide-soignant` FR BE CH | IT 11 resultados, ninguna página con 4+; FR/BE/CH ruido de novelas |
| Vocabulario (1) | `6 Boni inklusive` DE AT CH | Katrin Wagner 15 ads (12-03/04, patrones de costura = manualidades, ignorada), Taschenkiste, LumenAkasha |
| Operadores (2) | `Mathe fertig` DE AT CH · `schede illustrate riparazione` IT CH | DE solo app de series; Centro Chiavi Auto Italia IT 49 ads (12-03, 0 sobrev.) |
| Exploración (12) | 6 fábrica (`lettres types`, `agrément assistante maternelle`, `fac simile lettere`, `Tagesmutter werden`, `positief opvoeden`, `HACCP Konzept`) · 2 huellas (`quiz commentati`, `arbeitsbuch pdf`) · 2 molde × tema (`Mitarbeitergespräch Vorlagen`, `modèles lettres bail`) · 2 momentos (`scheiding checklist`, `kit divorzio`) | `agrément assistante maternelle` → L'Année d'Éveil Prête (pasa); `positief opvoeden` → 2 descartes por gate |

Tablas completas de los dos subagentes Sonnet (sin reintentos).

## Páginas verificadas (paso rápido / completo)
| Página | País | Cohorte / activos | Veredicto |
|---|---|---|---|
| L'Année d'Éveil Prête `1436576162862622` | FR | **11 / 21** (reloj creación y entrega) · BE 0 · CH 0 · ALL FR 110 (50 visibles) | **pasa → tarjeta** |
| Download Studio `1344017652136102` | CH | 14 / 19 repartidos en 5+ ofertas | vigilancia (re-conteo 12-09 por título) |
| Katrin Wagner `1574866855706266` | DE | 0 / 15 (todo 12-03/04); AT CH mismos ads | < 4; manualidades (excluido) |
| Anouk Visser `1385452141311812` | NL | ≥ 16 / 50 (81 est.) | [gate: físico]: snapshot 1158473853717658 → `monsori.nl` «Dromia» almohada física, 100 noches de prueba |
| Hoogsensitief opvoeden `1536740833311352` | BE | 12 / 13 (tanda 29-30 mayo) | [gate: físico + A]: landing `zitdazo.be/mijnhoofdislava` = libro impreso «Mijn hoofd is lava!» 19,99 € + envío, autor Steven Gielis (persona real, redes) |
| Digital Premium `1194310883757862` | BE | 2 activos | < 4 |
| Luna Noire `978656985328281` | CH | 0 activos (ALL 29) | sin actividad |
| Centro Chiavi Auto Italia `1509949865532130` | IT | 0 / 49 (12-03+) | señal |
| Smarter Guides HQ `1459644813890377` | IT | 0 / 10 (12-03) | ya visto (RAW 11-30 EN); señal |
| Operadores (Etapa 0) | — | PhysioAtlas DE 0 · Didactalab FR 0 · Visueller Therapie-Atlas DE 50 vis. (76) · Sprachfluss DE 50 vis. (82) · Download Studio CH 19 | sin SKU nuevo |

## L'Année d'Éveil Prête — detalle
- Snapshot 1476451314678572 y landing `anneedeveil.impultienda.ar` abiertos con Firecrawl. Filtros: A pasa (sin persona, «ressource indépendante», vendedor Making Support); B pasa (quiz → checkout, sin WhatsApp); C: único producto con bumps incluidos en el precio; D PDF + Word ✅.
- Cosecha: ángulo «Il ne vous manque pas d'idées. Il vous manque une journée qui marche pour les trois âges.» · avatar assistante maternelle 0-3 años, renovación de agrément / visita PMI · hueco geográfico: `agrément assistante maternelle` solo FR; `Tagesmutter werden` en DE/AT/CH sin este molde · ancla de precio 21,16 € (valor tachado 165,36 €) · «Ce n'est pas pour vous si… crèche».
- `ALL`: 110 anuncios en total (50 visibles), 21 activos → rota creativos; los apagados son tests de ángulo.

## Cosecha de los que no pasan
- Hoogsensitief opvoeden / Anouk Visser: demanda de crianza (NL/BE) vive en físico (libro, almohada) y servicios: hueco de formato para un PDF/workbook digital «omgaan met boosheid» en NL/BE.
- `kit divorzio`, `modèles lettres bail`, `Mitarbeitergespräch Vorlagen`: 0 activos → hueco; el sufijo «Vorlagen»/«modèles» trae solo novelas o servicios.

## Cobertura
20 keywords barridas (todas con tabla), 8 pasos rápidos + 1 completo, 5 operadores, 3 Firecrawl con créditos. Firecrawl funcionó; formato `query` no disponible (lectura en markdown).
