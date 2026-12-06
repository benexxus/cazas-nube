# BR · 2026-12-06 (dom 01:35 Madrid) · lint de la cola + embudo de 20 keywords

## Lint de la cola BR
- 15 nodos BR `virgen` (educacion-fisica-mapas, manuales-de-oficio/ar-condicionado-whatsapp, planners-digitales, estudios-biblicos-pdf, mapas-visuales-concursos-fabrica, off-grid, manuais-visuais-agro, br-kits-por-asignatura, ferramentas-guia, pasta-sanitaria-pops-clinicas, atlas-anatomia-movimiento…): ninguno `descartado`; ningún 🟠 BR vencido. `reforma-tributaria-visual` queda ⛔ (cerrado por Carlos el 12-02).
- Nodo nuevo: `profesiones/manuales-de-oficio/hvac-vrf` (Obrino, ver abajo).

## Etapa 0 · ronda de operadores BR (5 más viejos), una consulta cada una, `ACTIVE` + BR
| Operador | page_id | Activos | Hallazgo |
|---|---|---|---|
| Guedes Serviços | 1315091175012794 | 17 | mismo título «Apenas 10 reais» (WhatsApp, gate fuera); sin título nuevo |
| Mapas da Guarda | 1281225235079752 | 6 | reencendida: «Mapas mentais da Guarda de Campinas», 6 ads de 12-05 (0 con 7+ d); sin cambio de fondo |
| 52 Estudos Bíblicos para Homens | 1365624093309422 | 37 | **21 / 37** con 7+ d (antes 25 / 46); sin título nuevo; ya tiene tarjeta |
| NeuroKit Clínico BR | 964287390098744 | 82 (50 visibles) | los 50 visibles son de 12-04 en adelante (TCC ansiedade 60 fichas, 76 práticas corporais, 80 fichas álcool e drogas, luto 78); sin título nuevo |
| Notion Estudos | 128822573650748 | 147 (50 visibles) | visibles: TO 10 y Psicologia 10 (11-30), Nutrição 10 (11-25), Gastronomia 10 (11-06), Estética 10 (11-05); sin título nuevo |

## Etapa 1 · barrido (2 subagentes Sonnet, 20 keywords, BR / ACTIVE / limit 50; ninguna dio cero)
| # | Motor | Keyword | Páginas con pinta de infoproducto |
|---|---|---|---|
| 1 | espejo | psicologia em mapas | Psicologia 973348565862825 (15) · Psicologia Constante · Atlas da Psicanálise · Mari Martinez · Editora Amaral… |
| 2 | espejo | inglês ilustrado | **Obrino 1395183823674041 (4)** · Grammar Crew, Prof. Gisele Alves, Aprendendo Melhor… (≤5 ads) |
| 3 | espejo | projeto van camper | ninguna (1 resultado, vehículo) → hueco |
| 4 | vecino | atlas de fisioterapia | Atlas da Radiografia 1533337169854239 (15) · Lumix Prime · Mapasdofisio · Guia do Fisioterapeuta |
| 5 | vecino | mapas mentais odontologia | Mundo das Lembrancinhas Criativas 1046060531921779 (7) · Resumos Odonto · Clube da CYBER Segurança 1317932848069176 (11) |
| 6 | vocabulario | combo visual | Marcelomapas (2) |
| 7 | operadores | notionstudies | Notion Estudos (38) |
| 8 | operadores | didactalab | KINEA Yoga Anatomie (32) |
| 9 | exploración-fábrica | materiais para psicólogos | Consultório em dia (1) · Alcance Total (2) · Visual Profissional Estratégico (1) |
| 10 | exploración-fábrica | devocional digital | ≈ 20 páginas de 1-4 ads (Natal, 365 dias…); Helena Prado 8 (físico/digital) |
| 11 | exploración-fábrica | modelos de procuração | Amplicode 186480177871704 (11-12) · Kit Passageiro Aéreo (2) |
| 12 | exploración-fábrica | abrir delivery | ninguna |
| 13 | exploración-fábrica | planilha controle de estoque | Lucro Na Mesa, LaunchUp… (1 ad c/u) |
| 14 | exploración-fábrica | nota fiscal MEI | Camila Barbosa 1452924184566786 (9, «MEI 2027 em 30 fichas R$ 10» → local) |
| 15 | exploración-huella | guia ilustrado | ≈ 30 páginas, casi todas de 12-05 (1-9 ads) |
| 16 | exploración-huella | resumo visual | ≈ 20 páginas de mapas por concurso (local) y Felipe Pereira 160554947143013 (8) |
| 17 | exploración-molde | guia de identificação plantas | Id_species 107542925773593 (5-16), Agro Ilustrado, Rogerio Pereira |
| 18 | exploración-molde | modelos de carta cobrança | ninguna (consórcios) |
| 19 | exploración-momento | kit primeiro bebê | Antes do Bebê 1508718855653554 (9) · Preparar Pai e Mãe (4) |
| 20 | exploración-momento | kit aposentadoria | ninguna con molde (Vanguarda Visual Law 1, Pinturas da Sueli: manualidades) |

## Etapa 2 · verificación (10 páginas nunca vistas, todas de `grep -rl` = 0 resultados)
Paso rápido (`page_ids` + BR + ACTIVE), corte por fecha: sobrevivientes = ad_creation_time ≤ 11-29 ~01:00 UTC.
| Página | page_id | Sobrev. / activos (BR) | Veredicto |
|---|---|---|---|
| **Obrino / HVAC Academy** | 1395183823674041 | **22 / 24** (ALL: 23, ningún test fallido visible) | **PASA → tarjeta** |
| Amplicode | 186480177871704 | 12 / 12 (más viejo 11-02) | gate: local + A (ver abajo) |
| Id_species | 107542925773593 | 16 / 16 (más viejo 07-jul) | gate: A + C (ver abajo) |
| Mundo das Lembrancinhas Criativas | 1046060531921779 | 7 / 7 (todos 11-22, una fecha) | cerca; landing sin abrir |
| Bruna Duarte | 1237699976099910 | 3 / 18 | <4 |
| Psicologia | 973348565862825 | 0 / 20 (tandas 12-01, 12-03, 12-05) | tester; «100 mapas de Psicopatologia R$ 9,90» |
| Atlas da Radiografia | 1533337169854239 | 0 / 15 (12-04) | tester |
| Antes do Bebê | 1508718855653554 | 0 / 10 (12-05) | tester; «97 mapas + 8 bônus R$ 19,90» |
| Felipe Pereira | 160554947143013 | 0 / 15 (12-03 a 12-05) | portafolio «+150 Mapas Visuais» (cinesiología, registros públicos, CNC, ferragens) |
| Clube da CYBER Segurança | 1317932848069176 | 0 / 11 (11-29 a 12-05) | tester |
Apareció solo en BR en las tablas (la sesión es BR).
Pendientes sin verificar por tope de 10: Camila Barbosa (MEI 2027, local por naturaleza), Editora Amaral (concursos SP/DF, local), Estudos em Mapa (Reforma Tributária, cerrado), Agro Ilustrado 1382189194988901 (R$ 10, 4), Mapasdofisio 1522237197630562, Professora Aline Melo 431682213357578, Atlas da Psicanálise 1419964007867882 (1 ad cada una).

### Obrino (tarjeta)
- Snapshot (anuncio 1869895214163465, Firecrawl) → landing `obrino.com.br/sistema-vrf` (Firecrawl, markdown completo con pie): **Manual Visual de Sistemas VRF e VRV**, PDF de 60 páginas, 8 módulos, 3 casos prácticos; **R$ 19,90** (solo manual) o **R$ 37** (+ 3 bonos: checklist, tabla de defeitos, glosario PT/EN); Pix, tarjeta o boleto; acceso por e-mail; garantía 7 d; «produto digital, sem envio físico».
- A ✅ marca de tienda («Obrino», operada por Fullpixel LTDA, São Paulo); testimonios genéricos; sin persona. La página de anuncios rotó de nombre a «HVAC Academy» el 12-06 (2 ads nuevos «Combo Chillers + Torres por R$ 47» y «Manual Visual VRF e VRV»). Reseñas mencionan «os três manuais da loja» y un upsell de «Câmaras» → portafolio de manuales visuales de refrigeración.
- B ✅ checkout propio, pago único. WhatsApp solo aparece en el pie como atención al cliente; la venta no es por WhatsApp. C ✅ sin back-end visible. D ✅ PDF.
- Longevidad por API: más viejo 2026-10-27 (≈ 40 d), 19 ads de esa tanda, 3 del 11-14, 2 de hoy. Fechas distintas ≥ 3 ✅; ≥ 1 ad en los últimos 30 d ✅. Relanzamiento: los 2 ads nuevos son 9 % de los 22 → sin alerta.
- Local: no (VRF/VRV es universal). Ya en cerebro: no (`grep` de page_id y de «VRF» en cazas/ y RAW: nada).
- Molde en otros mercados: 🇲🇽 **Carlos Medina** (`570406022821396`) «Sistemas VRF / Manual Visual de Sistemas VRF», 111 est. activos, ads desde el 11-28 (≈ 8 d); 🇺🇸 «VRF training manual» 0 resultados → hueco (señal).

### Amplicode (descarte, no va a bandeja)
Landing `lp.amplicode.com.br/kit-holding-elite` (Firecrawl): «Kit Holding Elite», +25 modelos Word de contratos de holding familiar / patrimonial + 7 ebooks, R$ 67 (9× R$ 8,56), Hotmart. **[gate: local]** depende de derecho societario y tributación brasileños (CC, ITBI/ITCMD, JUCESC, Reforma Tributária); **A** firmado por Isaque Francelino (abogado) y Mileide Weber Francelino (contadora), «especialistas por trás do kit» (Yangoo Contabilidad Digital). 12 / 12 sobrevivientes en BR no cambia nada. Ángulo para cosechar: «modelos prontos para copiar e colar» a profesionales (abogados y contadores). Hueco de formato: ninguno.

### Id_species (descarte, no va a bandeja)
Snapshot → `guiadecampoespeciesarboreas.idspecies.com.br` (post-compra: guía de espécies não arbóreas 101 sp., de R$ 87,90 a R$ 29,90, Hotmart, «ao concluir, a oferta do curso é liberada»). Dominio raíz `idspecies.com.br`: **consultoría ambiental** con equipo técnico nombrado (Thiago Assis, Cassiano Cardoso, ingenieros forestales), servicios de identificación botánica, mentoría, comunidad «Modo Campeiro» y WhatsApp de contacto. **[gate: A + C]**: marca de empresa de servicios con expertos y el guía es front-end de curso/mentoría. 16 / 16 sobrevivientes en BR (anuncios del 07-jul al 11-25). Hueco de formato: guía de campo por bioma (Caatinga / Cerrado / Mata Atlântica) vendido solo con consultoría detrás; el PDF puro está libre.

## Cosecha de lo que no pasó
- Psicopatologia en 100 mapas (R$ 9,90, «A diferença está em…» como ganchos), tester de 3 tandas desde el 12-01: si sobrevive a 12-09, candidato. Sin re-conteo (señal < 4).
- Kit Antes do Bebê (97 mapas + 8 bônus, R$ 19,90, 12-05): molde «kit de papeles de un momento de vida» aplicado a primer bebé; re-medir con el barrido.
- Hueco: «projeto van camper» BR 0 anuncios de infoproducto (el Van Build Blueprint 🇺🇸 117 / 125 no tiene espejo en BR).
- Lead magnets: Ciclo CEAP «Mapa de Instrumentos por Queixa Clínica» (gratis, 4 ads, 12-02) → lead-gen.

## Motores (para el tablero)
espejo 3 (1 pasa: Obrino) · vecino 2 (0) · vocabulario 1 (0) · operadores 2 (0) · exploración 12 (0 pasan; Amplicode e Id_species cayeron en el gate)
> Nota: Obrino apareció en el barrido de `inglês ilustrado` (espejo) con «Manual Visual VRF/VRV a partir de R$ 19,90» (4 ads). Motor que lo trajo: **espejo**.
Moldes nuevos 🆕: ninguno (manual visual de oficio entra en «material visual de profesión»).

## Cobertura
20 / 20 keywords barridas (2 subagentes, ninguna repetida con ALL porque ninguna dio cero) · 10 / 10 páginas verificadas (paso rápido; paso completo y Firecrawl en Obrino, Amplicode e Id_species) · 5 / 5 operadores de la ronda · ALL en Obrino (23, sin tests fallidos) · mercados de la sesión: BR.
