# ESTE · 2026-12-07 (lun, 20:41 Madrid) · modo B · nodo `fotografia-celular` (HU; molde en RO PL CZ)

Evidencia: API (`ads_library_search`) + Firecrawl (snapshot y landing). Sin tarjetas.

## Embudo
- Etapa 1: 20 keywords en 2 subagentes Sonnet (ambos devolvieron tabla): espejo 3 · vecino 2 · vocabulario 1 · operadores 2 · exploración 12 (6 fábrica, 2 huellas, 2 molde × tema, 2 momentos). Un país por keyword.
- Etapa 0 (ronda de operadores, 5): Anna Majewska PL (158 est., 50 visibles, sin SKU nuevo) · Edu Digital HU 0 activo · Atlas Terapeutic Vizual RO 17 activos, todos FizioHarta/atlas del 12-01 al 12-05, 0 sobrevivientes · Dojrzała Miłość PL 40 (misma oferta) · Emocjonalna Równowaga PL 57 est. (misma oferta). Sin SKU nuevo.
- Etapa 2: 8 pasos rápidos + conteos en PL CZ HU de la única página que pasó el rápido.

## Cobertura (por motor)
| Motor | Keywords (país) | Resultado |
|---|---|---|
| espejo | atlas anatomie yoga (RO) · anatomia jogi atlas (PL) · jóga anatomie atlas (CZ) | cero con ACTIVE; con ALL: KINEA RO 7, PL 32, CZ 15 (apagados); Atlas Asana Yoga PL 10, Anatomia na Macie PL 8 (ALL). **Hueco: el molde del atlas de yoga no tiene ningún activo en RO PL CZ** |
| vecino (nodo) | fotografie cu telefonul (RO) · fotózás telefonnal (HU) | RO: Fotografie cu Samsung (ver abajo); HU: 0 ofertas |
| vocabulario | v obrazech (CZ) | Rowan House Press, Fernanda Oller (ya vistas), Recursos Online 0 / 7, Clear Path Guides 0 / 9, Mapa hmatníku 3 / 35 |
| operadores | impultienda poradnik (PL) · impultienda útmutató (HU) | recetarios y manualidades (excluidos), Bence - Jobb Élet 0 / 26, The Ebook Library 0 HU |
| exploración | diversificare bebeluș · planner nuntă printabil · descarcă ghidul · pensionare ghid (RO) · plan kalisteniki · biznesplan wzór · przeprowadzka checklista (PL) · spánek miminka · svatební checklist (CZ) · baba alvás · lépésről lépésre útmutató · költözés checklist (HU) | sin páginas con 7+ días y producto digital; GoPublish RO (curso KDP + comunidad 47 € / mes) y Educația financiară RO (0 activo) |

## Páginas verificadas (paso rápido)
| Página | page_id | País | cohorte / activos | Veredicto |
|---|---|---|---|---|
| Fotografie cu Samsung | `261849767018422` | RO | 20 / 20 (más vieja 2026-06-02; ≥ 3 fechas; 1 ad del 11-30) · PL CZ HU: 0 activos | **[gate: D]** ver abajo |
| Recursos Online | `440162265843018` | CZ | 0 / 7 | [<4] |
| Clear Path Guides | `1555572524296271` | CZ | 0 / 9 | [<4] |
| Mapa hmatníku | `1388156157717914` | CZ | 3 / 35 (una tanda del 12-05; 11-15, 11-26, 11-29) | [<4] |
| Bence - Jobb Élet | `1537140896138533` | HU | 0 / 26 | [<4] |
| The Ebook Library | `1385522071308528` | HU | 0 / 40 (20+ ads son rusos) | [<4] |
| GoPublish | `113928120412954` | RO | 38 activos; curso KDP + comunidad | [gate: curso / membresía] |
| Educația financiară | `1858289877524323` | RO | 0 activos | [<4] |
| KINEA Anatomia Jogi | `1474637422394343` | PL | 0 activos | [<4] |

## Fotografie cu Samsung (RO) — descarte por gate, landing abierta
- Anuncio: «Peste 35.000 de studenți mulțumiți!», «cursul meu online de fotografie cu Samsung»; destino `ro.thesamsungphotography.com/samsung-photography-masterclass/`.
- Entregable de la oferta de 49 lei: 4 eBooks (114 + 88 + 91 + 113 págs.), checkout CartFlows. **Pero** `/pricing/`: 49 lei = acceso de 4 semanas, se renueva solo a **149 lei cada 4 semanas** a un «Samsung Photography Hub» (40+ videotutoriales, 50+ posts exclusivos, acceso a contenido nuevo). Menú «Anulează abonamentul». Es una **suscripción con área de miembros y video** → Filtro D (⛔) y C (el front es carnada de la suscripción).
- Filtro A: «Avram Cazacu» como autor/fundador, Facebook e Instagram de la marca, «Popie Group LTD»; persona no verificada (puede ser inventada: red de subdominios por país). No se necesitó para decidir.
- Hueco de formato: el único producto del tema en RO es suscripción en video. Un PDF de «funciones ocultas del celular» (Samsung, iPhone) no tiene oferta en RO ni en HU: demanda probada solo en curso, el PDF está libre.

## Cosecha
- Espejo yoga: 0 activos en RO PL CZ, KINEA probó y apagó los tres (PL 32 ads, CZ 15, RO 7). Dato de lanzamiento: hueco del atlas de yoga en el Este.
- Molde «v obrazech» (CZ): operadores multi-tema (Rowan House Press, Recursos Online, Clear Path Guides) con tandas del 12-01 al 12-05; re-conteo en la ronda de la PC si siguen.
- Precios vistos: 29 zł (muzykogramy, PL), 49 lei (eBooks de celular, RO).

## Técnico
- Todo correcto; Firecrawl con créditos. Un `mcp__Meta_Ads_Library__ads_library_search` por consulta, `client_conversation_id` compartido por cada actor.
