# ES 2026-11-29 (dom) — lint de la cola + embudo con semillas

## Embudo
- Etapa 1: 40 semillas ES × CO MX ES CL PE (24 huellas: 16 nunca usadas + 8 de 7+ d; 16 molde × tema nunca usadas), 4 subagentes Haiku. Solo el lote 4 devolvió tabla completa; los lotes 1-3 llegaron parciales (no repetidos con Sonnet: ruido alto, ver abajo). Keywords de precio ($24.900, S/ 19.90, USD 7, 12 €, 7,90 €, $4.990) devuelven tiendas: no sirven.
- Etapa 0 (ronda): Magnus PE 11 / 18 (WhatsApp); Estudia Sencillo MX, Pautas Listas ES, Mente Académica CO en tope 50 sin SKU nuevo; Fichas Foto Pro CO 26 / 26.
- Etapa 2: páginas verificadas: Bienestar Emocional, Decoración Con Globos de Cero a Pro, Ducasidad, El Rincón de las Maestras, Hidro Verde, Tu Vida Organizada (CO 0 activos al re-buscar), Cuaderno de Medicina APP (ya en «Para re-contar»).

## Cobertura por página (corte de 7 d = creación ≤ 2026-11-22 01:05 UTC)
| Página | page_id | País | sobrev. / activos | Nota |
|---|---|---|---|---|
| Bienestar Emocional | 1068310459696756 | CO | 20 / 38 | Kit Adolescentes; por entrega también 20; tandas 11-08/12/14/16/19/22/26 |
| | | MX · ES | 20 / 38 · 20 / 38 | la API devuelve los mismos 38 ads |
| Decoración Con Globos | 1355989277604026 | CO | 45 / 45 | más viejo ~10-27 |
| | | ES | ≥ 32 / 50 (tope; piso) | 129 estimados; sin cortar porque el piso ya pasa |
| | | CL · PE | 50 tope · ≥ 21 | solo sweep |
| Ducasidad | 105873168685202 | MX | 16 / 17 | WhatsApp, $50 MXN → [gate: WhatsApp] |
| El Rincón de las Maestras | 1343745918829381 | MX | 4 / 14 | vigilancia |
| Hidro Verde | 708251669040510 | CO | 0 / 33 | lote único 11-23 |

## Verificación con Firecrawl
- Snapshot `1015885817600521` → landing `kit-para-adolescentes.impultienda.ar`: US$ 16, checkout, PDF imprimible; «Sobre mí: Aldana Riva, psicóloga» + foto → Filtro A parcial.
- Snapshot `1668483804697740` → `decoglobosceroapro.com`: libro PDF 100 fichas + 5 bonos, US$ 14,90, vendido por Magic Hands Creations Studio LLC, sin cara. Posible nicho excluido «manualidades» → señal.
- Snapshot `1452117433800462` (Ducasidad): botón `api.whatsapp.com`, $50 MXN.

## Resultado
1 tarjeta (Bienestar Emocional). Globos a decisión de Carlos. Alta: nodo `salud-mental/kits-terapeuticos-psicologos`; nodo `decoracion-globos-pdf` pendiente de decisión.
