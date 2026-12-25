# CEREBRO.md — lo que el cerebro de Carlos ya sabe de cazar

> **Puente cerebro → nube.** Este archivo es una copia destilada del cerebro local de Carlos
> (Obsidian, en su PC), hecha a pedido suyo. Las rutinas no pueden leer su PC: **lo que sabe el
> cerebro llega acá**. Última sincronización: **2026-11-29** (local ↔ nube: misma
> `skills/cazar/SKILL.md` en la PC y acá). Se rehace cuando Carlos pide «sincronizá el cerebro
> con las cazas».

## 0. Nichos excluidos (Carlos, 2026-11-29 — PC y nube)

**Neurokids · recetarios · manualidades · actividades para adulto mayor.** No se generan keywords,
no se perforan, no se siguen en modo C y no llevan tarjeta aunque pasen la vara. Si emergen en
modo A, se ignoran. En una página multi-oferta se cuentan solo las ofertas no excluidas.
**Religioso dejó de estar excluido el 2026-11-29**: se caza como cualquier nicho.

🟣 **Excepción ASIA (Carlos, 2026-12-03):** en 🇯🇵 🇹🇼 🇰🇷 estos cuatro nichos **se cazan** como cualquier otro («Asia
es un mercado diferente»). Lo que pase la vara y el gate va a la bandeja con la marca 🟣 «excluido en occidente, vende en Asia».
En los otros 22 países siguen excluidos.
>
> **Jerarquía:** en **evidencia y criterio** (vara, gate, score, cómo se cuenta, cómo se
> escribe) **este archivo manda sobre `skills/cazar/` y `modos-y-bandeja.md`**. En lo
> **técnico** (git, sin navegador, horarios) manda `NUBE.md`. Una rutina **no edita este
> archivo**.

---

## 1. La vara — 10+, por oferta y por país, igual en todos los mercados

> **Decidido por Carlos el 2026-11-20.** Reemplaza la vara por región (20 / 30) de la mañana
> del mismo día. Vale en las cinco sesiones (EN · BR · ES · EU · ESTE).

**Sobrevivientes** = anuncios creados hace **7 días o más** y **todavía activos**, contados
**en el país cazado** y **sobre la misma oferta**. El total de activos es contexto, nunca
evidencia.

| Veredicto | Sobrevivientes (oferta × país) | Qué hace la rutina |
|---|---|---|
| **Pasa** | **10+** | gate de 5 filtros → si pasa, **tarjeta** |
| **Cerca** | 7-9 | señal en «Señales del día» con **fecha de re-conteo** (+3 d y +7 d). Ni tarjeta ni descarte |
| **Vigilancia** | 4-6 | señal en «Señales del día» con **fecha de re-conteo** (+3 d y +7 d). Ni tarjeta ni descarte |
| Señal | < 4 | a lo sumo una línea de señal, sin re-conteo |

- **Re-conteo (Carlos, 2026-11-23 y 2026-12-22):** observación y ✅, **hoy + 3 d**; 🟡 y 🔵, a los **3 y 7 d** (regla arriba de §9). Al re-contar, la oferta sigue si conserva **10+ con 7+ días** en ese país, sin importar cuántos apagó. **Nunca un porcentaje.** Si baja de 10 → cerca o vigilancia, con re-conteos a los 3 y 7 d.
- **WhatsApp afuera, sin excepciones (Carlos, 2026-11-23):** venta por WhatsApp/Messenger o mensaje directo = descarte, aunque pase la vara. **Desde el 2026-12-01 vale igual para LINE y KakaoTalk** (Asia: «LINEで無料鑑定», «카카오톡 채널»).
- **Local, no escala, sin excepciones (Carlos, 2026-12-02):** si el contenido depende de la ley, los impuestos, los trámites, un examen o una certificación de **un solo país** (reforma fiscal, edital de concurso, examen de la orden, trámites rurales), es **descarte `[gate: local]`** aunque pase la vara. Ni tarjeta ni señal. Pregunta: ¿el producto se traduce a otro mercado sin reescribir el contenido? Lo que no escala es el contenido, no el país (ningún país se descarta). Casos: Mapa Fiscal 🇲🇽 13/32, Reforma Tributária 17/26, Imóvel Rural 10/21 y Edital OAB 14/55 🇧🇷.
- **Adaptado al país no es local (Carlos, 2026-12-03):** si el mismo formato se vende igual en otros mercados y solo cambia la parte legal (guías por cantón o estado, modelos de testamento del país), **clasifica**. Caso: Le Classeur Si Demain 🇨🇭 (Equilia, 183 / 224), el mismo molde que los kits de herencia y papeles de 🇬🇧 y 🇦🇺. Local es solo lo que no tiene equivalente afuera: un examen, una reforma o un trámite de un solo país.
- **Un solo número en todos los países**, sin vara por región.
- **Whale = 100+ sobrevivientes**, una oferta, un país. Un whale **no se salta el gate**.
- **Reporte:** el veredicto — «pasa», «cerca», «vigilancia». El conteo crudo
  (`sobrevivientes / activos`, con qué reloj, ver §2) va en el informe de `RAW/cazas-auto/`.
  Con `limit: 50` lleno, el número es **piso (`≥`)**.
- **Las tandas no se piden.** Son contexto: no aprueban ni tumban un candidato.
- **Ratio** `sobrevivientes / activos` = salud; se lee contra la longevidad.
- **Se cuenta por OFERTA, no por anunciante.** Un anunciante con 20 verticales de 5-8
  anuncios no es un winner: es un portafolio (caso *The Ascent Club*).

## 1-bis. 🇧🇷 Brasil solo fuente (Carlos, 2026-12-12; copia exacta de la skill `cazar`, no se edita acá)

<!-- regla:brasil-solo-fuente -->
**🇧🇷 Brasil es solo FUENTE, no mercado de venta** (Carlos, 2026-12-12: *«Brasil por ahora no va como
mercado de venta para nosotros tampoco»*). Se sigue barriendo y cazando ahí —es la cuna de las olas
low-ticket y muestra lo que después llega a los demás—, pero **no se lanza ningún producto en 🇧🇷**:
`pais-supremo` no lo propone, el hueco de arbitraje ④ no lo cuenta como destino y no entra en la
prioridad de destino. No es un descarte del país ([[ningun-pais-se-descarta]]): se sigue midiendo, y
es «por ahora»: solo Carlos lo cambia. *Fuente única: la skill `cazar`; las copias las escribe
`scripts/bloques.py`.*
<!-- /regla:brasil-solo-fuente -->

## 2. Cómo se cuenta sin engañarse (correcciones de método ya pagadas)

1. **El barrido tiene dos pasos.** Paso 1: `search_terms` → solo sacás `page_id` y nombres
   de oferta, **ninguna edad**. Paso 2: una consulta por `page_id` + `countries` → ahí se
   cuentan sobrevivientes. El techo de 50 devuelve lo **más nuevo**: contar sobre el paso 1
   da ceros falsos.
2. **Si el paso 2 devuelve 50, cortá hasta bajar de 50:** por país, por oferta
   (`search_terms: "<título de la oferta>"`). Con +50 activos, cortá por **los dos países de
   la vara y uní las listas**: cada corte trae un subconjunto distinto (caso *Energy
   Profitable*: la tanda más vieja solo apareció en el corte 🇬🇧).
3. **Dos relojes.** `ad_creation_time` (creación) y `ad_delivery_start_time` (entrega)
   difieren 1-2 días. Si el veredicto depende de **una tanda de 7-9 días**, decide el de
   **entrega**, y si discrepan **gana el que deja al candidato afuera**.
4. **`ALL` sobre todo candidato que llega al gate** (`page_ids` + `countries` +
   `ad_active_status: ALL`) y comparar con `ACTIVE`: las ofertas apagadas son **sus tests
   fallidos** — anotarlas en el informe («dónde ya se probó y falló»).
5. **Un cero en el paso 1 no dice nada del mercado.** Un cero en el paso 2 sobre un
   `page_id` sí es un hecho. En húngaro (lengua aglutinante) un cero vale todavía menos.
6. **Un número grande de resultados NO es un nicho ocupado**: mirá cuántos anunciantes
   distintos hay y si venden lo nuestro (una app puede llenar un barrido entero).
7. **No se puede cazar por plataforma de cobro.** `hotmart`, `kiwify`, `digistore24`,
   `whop.com`, `myshopify.com`, `pay.hotmart.com`, `pay.kiwify.com.br` son **keywords
   contaminadas**. La excepción es **`impultienda`**: aloja cada tienda en
   `<tienda>.impultienda.ar` y el nombre aparece en el anuncio.
8. **El dominio raíz vacío no prueba que no haya landing** (Shopify esconde `/pages/`). La
   landing se saca **siguiendo el link del anuncio**. El handle de la tienda no es marca
   personal: decide quién cobra.
9. **La API no ve los apagados; la web infla con versiones** (2026-11-22). Con `ACTIVE`, la API devuelve
   anuncios que la web ya muestra «Inactivo» (Paul Miller 🇨🇿: 14 «sobrevivientes», todos apagados). La web,
   a su vez, agrupa versiones («N anuncios usan este contenido») bajo la fecha del anuncio más viejo, y
   contarlas con esa fecha infla (Céline Moreau 🇫🇷: 10 en la web, 5 por API). Regla: **página × país con
   menos de 50 → manda la API, anuncio por anuncio**; con 50 o más → la web, contando cada tarjeta una vez
   (piso) y las versiones solo como techo. Los apagados solo se confirman en la web.
10. **Tope de 50: se corta, no se declara indeterminada** (`NUBE.md` §7, Etapa 2.3): `search_terms` con el
   nombre del producto, por oferta y por país, hasta bajar de 50.

## 3. El gate — cinco filtros eliminatorios

| | Filtro | Pregunta |
|---|---|---|
| **A** | Marca personal | ¿Hay una persona con audiencia detrás? (anuncios + dominio raíz + About + pie de página + redes) |
| **A-bis** | Marketplace de expertos | ¿Cada producto necesita un experto con credenciales a cámara? |
| **B** | Embudo | ¿La página está diseñada para vender un infoproducto con checkout? **WhatsApp / mensaje directo = ⛔ sin excepciones (2026-11-23)** |
| **C** | Back-end | ¿El front-end se sostiene solo o es carnada? |
| **D** | **Entregable** | **¿Qué tendríamos que producir?** PDF / guía / plantilla ✅ · video con instructor, libro impreso, área de miembros, suscripción, app, software ⛔ |

Patrones que ya cayeron: marca personal · marketplace de expertos · entregable que no
producimos · lead-gen a llamada · catálogo de terceros · producto físico · PLR/reventa ·
**ad arbitrage**.

- **Falsa marca personal hecha con IA → el Filtro A PASA** (Carlos, 2026-11-21). Muchos
  operadores inventan una persona con IA (nombre, cara, Instagram) para que la oferta parezca de
  un gurú. Antes de descartar por A, **verificar que la persona exista**: persona real = historial
  largo y anterior al producto, seguidores y comentarios orgánicos, video hablando sin cortes,
  rastro fuera de su propio embudo. Falsa = cara de IA, cuenta nueva, contenido solo del producto.
  Caso: *Chef Mari* / «Maria Maciel» 🇧🇷. **Si no se pudo verificar desde la nube, A queda «por
  verificar en la PC», nunca «descartado».**
- **Ad arbitrage disfrazado de nicho:** granjas de contenido que cobran por clic y no venden nada.
  Se ve en los títulos de la misma página: si mezclan temas sin relación (tiroides + camionetas
  usadas + quitanieves), es arbitraje. Otras firmas: CTA genéricos («Learn More») y una moneda que
  no corresponde al país. Un ángulo ocupado **solo** por arbitraje está libre como oferta: va como
  señal.
- **Marca personal: chequeo mínimo** — dominio raíz + About + **pie de página completo** (ahí
  aparecen membership, coaching, podcast, afiliados) + todas las redes. Si el anuncio va directo al
  checkout, ir igual al dominio raíz.
**Modelamos productos, no marcas.** Desde la nube, lo que no se pudo verificar se dice
(«embudo no verificado desde la nube»), nunca se inventa.

- **Original o clon (Carlos, 2026-12-12; PC y nube). No elimina: decide a quién se modela.** Copia exacta de la skill `cazar` (no se edita acá: lo escribe `bloques.py`):

<!-- regla:original-vs-clon -->
Sale del Manual de caza de Sin Filtros (parámetro 3: siempre se modela el original, nunca el clon).
**No es eliminatorio y no toca la vara:** decide **a quién se modela**. Corre sobre cada candidato que ya
pasó la vara y el gate. *Fuente única: la skill `cazar`; la wiki y `CEREBRO.md` son copias que escribe
`scripts/bloques.py`. Se cambia acá y se corre el script, nunca a mano en las copias.*

1. **Huella:** nombre del producto (2-3 palabras que se repiten en todos sus anuncios, no el gancho),
   dominio de la landing y título del entregable.
2. **Buscar a los otros:** `ads_library_search` por el nombre, `ad_active_status: ALL`, sin `page_ids`,
   en los países del idioma del producto, `limit: 50`; **guardar cada respuesta en un JSON**. En la PC,
   además, el dominio en la Library web.
3. **¿Es el mismo producto?** Clon solo si cumple **2 de estas 4**: ① mismo nombre de producto
   (2+ palabras) · ② mismo titular o promesa en la landing · ③ mismo entregable (título o portada) ·
   ④ precio dentro de ±20 %. Si no llega a 2, es un producto parecido del nicho: va al veredicto de
   competencia, no acá.
4. **¿Mismo operador?** Comparte pie de página, email, dominio o checkout
   ([[oferta-traducida-cuenta-una]]): sus fanpages suman.
5. **Veredicto, siempre con el script** (nunca a mano):
   `python -I scripts/original_vs_clon.py <json...> --candidato <page_id> --pais <XX> --hoy <AAAA-MM-DD> --mismo <id,id>`
   Devuelve la tabla por operador y la línea para la tarjeta.

| Parámetro | Valor | Origen |
|---|---|---|
| Quién es el original | El que arrancó primero, con más anuncios, días y gasto | Mentor |
| Si las señales no coinciden | Manda la fecha del anuncio más viejo (reloj de entrega) | Propuesto, aceptado el 12-12 |
| Fechas a menos de 14 días | Decide quién tiene más sobrevivientes 7+ días | Propuesto, aceptado el 12-12 · **a revisar con los primeros 10 casos** |
| Mismo producto | 2 de 4 señales (paso 3) | Propuesto en la auditoría del 12-12 |
| Si el candidato es un clon | **«Modelar el original»** | Carlos, 12-12 |
| Si el original falla el gate | **«El clon sigue»**, si pasa la vara solo | Carlos, 12-12 |
| Dónde corre | **«PC y nube»** | Carlos, 12-12 |

| Resultado | Qué se hace |
|---|---|
| Original | Sigue igual. Se anotan los clones: cuántos y qué páginas |
| Clon y el original pasa el gate | **Se modela el original**: pasa a ser la fila del candidato, con sus números. El clon queda como señal de demanda |
| Clon y el original **falla el gate** (marca personal real, WhatsApp, local…) | **El clon sigue**, si pasa la vara solo. Se anota «original: <página>, falla <filtro>» |
| No se pudo resolver (sin resultados, tope de 50, fechas dudosas) | «Clon: por verificar». No frena al candidato |

En la tarjeta, ficha o informe va la línea del script: **«Original»** · **«Clon de <página> (original
desde <fecha>)»** · **«Clon: por verificar»**, con el link de la Library de cada operador.

**En la nube:** solo con la API (sin la Library web). La rutina **no cambia de candidato**: anota la línea
y Carlos decide en «procesá la bandeja». Lo que no resuelve va a «Para re-contar en la PC» con el motivo
«original vs. clon».
<!-- /regla:original-vs-clon -->

## 4. Score de 4 señales (solo si pasa el gate)

① longevidad: sobrevivientes a **45+ días** · ② volumen: **50+** sobrevivientes, un
jugador, una oferta, un país · ③ duplicación: mismo creativo **10+ veces entre los
sobrevivientes** · ④ hueco de arbitraje en un destino. 4/4 = A · 3 = B · ≤2 = observar.

## 5. Cómo se escribe (reglas de Carlos)

- **Ningún país se descarta.** Prohibido «DESCARTAR», «vacío», «quemado», «no volver» sobre
  un país. Se escribe el hecho con su alcance: *«🇭🇺: 5 anunciantes en 4 días, 0
  sobrevivientes, nicho X, fecha»*.
- **Nunca «quemado» sobre un nicho.** Semáforo: 🟢 2-6 anunciantes, ninguno domina · 🟠
  7+ con ofertas parecidas = **evaluable** (el diferencial es ángulo, avatar o mercado) ·
  🔴 solo si falla el gate o no hay demanda.
- **Un tester no es un hallazgo.** Algo con 0 sobrevivientes y horas de vida se escribe
  «OFERTA NO VALIDADA» con la tabla de umbrales al lado. **Hueco ≠ validado.**
- **Lo que no pasa se cosecha:** de cada descarte, en el informe de RAW, una línea con motivo ·
  ángulo citado textual · avatar · hueco geográfico (keyword exacta + países en cero) · **hueco de
  formato** (demanda probada solo en video, suscripción o físico = el PDF está libre) · ancla de
  precio. Una corrida sin tarjetas no es fallida si deja esto.
- En 🇧🇷 🇨🇴 🇲🇽 (y el Este): **mucho volumen con 0 sobrevivientes es timing, no demanda**.
  Ahí pesan más el Filtro A (marca personal) y el B (WhatsApp = descarte sin excepciones).

## 6. Footprints de formato (sesgan el barrido hacia PDF)

| Idioma | Footprints |
|---|---|
| 🇺🇸🇬🇧🇨🇦🇦🇺 | `printable` · `print-ready` · `instant PDF` · `instant download` · `worksheets` · `fillable` · `workbook` · `no-prep` · `done-for-you` · `templates` · `cheat sheet` · `binder` · `checklist` |
| 🇩🇪🇦🇹🇨🇭 | `zum Ausfüllen` · `druckfertig` · `Vorlagen` · `Sofort-Download` · `Arbeitsblätter` · `PDF zum Ausdrucken` · `Komplettset` |
| 🇫🇷🇧🇪🇨🇭 | `à imprimer` · `imprimable` · `modèles` · `téléchargement immédiat` · `fiches` · `classeur` |
| 🇮🇹🇨🇭 | `da stampare` · `stampabile` · `modelli` · `schede` · `download immediato` |
| 🇧🇷🇵🇹 | `para imprimir` · `imprimível` · `modelos` · `planilhas` · `apostila` · `download imediato` · `pronto para aplicar` · `fichas` |
| 🇨🇴🇲🇽🇪🇸🇨🇱🇵🇪 | `para imprimir` · `imprimible` · `plantillas` · `fichas` · `descarga inmediata` · `listo para aplicar` · `cuadernillo` · `guía paso a paso` · `formato PDF` |
| 🇳🇱🇧🇪 | `printbare werkbladen` · `werkbladen pdf` · `kant-en-klare sjablonen` · `direct downloaden` · `stappenplan pdf` |
| 🇵🇱 | `do druku` · `gotowe do wydruku` · `szablony` · `karty pracy` |
| 🇷🇴 | `de printat` · `printabil` · `șabloane` · `fișe` |
| 🇨🇿 | `k vytištění` · `pracovní listy` · `hotové šablony` · `okamžité stažení` · `ve formátu pdf` · `pracovní sešit` |
| 🇭🇺 | `nyomtatható pdf` · `feladatlapok` · `kész sablonok` · `azonnali letöltés` · `pdf útmutató` |

La lista larga por idioma (~40) sigue en `semillas.md` §1; esta tabla es la misma que la de
`skills/cazar/SKILL.md` en la PC.

**Anti-keywords:** si el nicho solo trae `video lessons`, `masterclass`, `membership`,
`subscription`, `paperback`, `free shipping`, es un **hueco de formato** (anotalo como señal).

**El formato que más rinde hoy en el cerebro: el «cuaderno ilustrado»** — PDF de 50-92 páginas,
una idea por página, dibujada («in pictures», «made visual», «in mappe», «în imagini»,
«illustriert»). Hay decenas de operadores; está en 🟠.

## 7. Ya cazados — van como SEÑAL, nunca como tarjeta nueva

Si aparece uno de estos `page_id`, **no es novedad**: si cambió algo (país nuevo, oferta
nueva, cruzó la vara) va **una línea** en «Señales del día» con el antes → ahora; si no
cambió, no se menciona.

| Producto (ficha en el cerebro) | Operador | `page_id` | Estado |
|---|---|---|---|
| 60 Esercizi per Ciclisti | Lorenz Varen | `1351005084760173` | Idea · candidata B |
| therapy-atlas-jp 36 / 66 · 🟣 ikiiki-rec-jp 30 / 32 · lgjpilates-jp 16 / 16 · swimcoach-jp 20 / 30 · facial-esthe-jp 20 / 30 · 🟣 ef-shien-jp 20 / 33 (🇯🇵, auditoría 03-12; el atlas 🇰🇷 ~2 activos) · legestejuste-jp 20 / 24 en observación | Northpage (portafolio, Impultienda en yenes) | `109412195383990` | Idea · 6 candidatos vivos (auditoría 03-12) · re-conteo 2026-12-06 |
| Le Classeur Si Demain 🇨🇭 183 / 224 | Equilia | `1372790255922822` | Idea · auditoría 03-12 ✅ #1 · whale |
| El Bajo Revelado 🇪🇸 154 / 166 (+ guitarra mastilrevelado 11 / 15) | Acordes en Claro | `1205940002609789` | Idea · auditoría 03-12 ✅ #2 · whale |
| Van Build Blueprint 🇺🇸 117 / 125 · Anesthesia Study System 🇺🇸 57 / 64 (+ cli 55 / 65, physioquickmaps 31 / 40) | Labdigital (red dgdownload) | `1332998043219880` | Idea · auditoría 03-12 ✅ #3 y #5 · whales |
| Atlas de anatomía del yoga 🇮🇹 79 / 79 | KINEA / Didactalab | `1304154212788791` | Idea · auditoría 03-12 ✅ #4 · whale |
| Farmstead 120 Projects 48 / 55 · Neuromap 50 / 55 🇺🇸 | Digital books (red dgdownload) | `1324311660754895` | Idea · auditoría 03-12 ✅ #6 y #9 · Farmstead whale |
| Spanisch Illustriert 30 / 30 · Italienisch Illustriert 29 / 29 🇩🇪 | Sprachfluss-Karten | `1173721545831519` | Idea · auditoría 03-12 ✅ #7 y #10 · Spanisch whale |
| Psicología en Mapas 🇨🇴 111 / 116 (+ inglés 69 / 75) | Atril Estudio | `1282575998279080` | Idea · auditoría 03-12 ✅ #8 · whale |
| Circuit Bench 🇺🇸 32 / 36 | Wren & Folio | `1512183731970548` | Idea · auditoría 03-12 ✅ #11 |
| Visueller Therapie-Atlas 🇩🇪 48 / 75 | Visueller Therapie-Atlas | `1489239604267149` | Idea · auditoría 03-12 ✅ #12 |
| 150 fiches d'anatomie de la musculation 🇧🇪 24 / 24 (+ packs bíblicos 14 / 14 y 12 / 14) | Camille Laurent | `1407481519105013` | Idea · auditoría 03-12 ✅ #13 |
| Consulting Management Explained 🇺🇸 28 / 34 | Business Explained | `105964635528739` | Idea · auditoría 03-12 ✅ #14 |
| Adult Voice & Resonance Clinical System | Adult Voice & Resonance | `1239610002573947` | Idea |
| Begin Early Activities | Rachel Bennett | `280579905138659` | Idea |
| Building Defects Atlas | Fernanda Oller | `1262265860313000` | Idea |
| Contabilitatea / Sudura / Teoria muzicii în imagini · Le Permis Bateau Illustré | Studio Facile (rota fanpages cada 2-3 semanas) | `1232011766670582` · `1272162682644374` | Idea |
| Cuadernos de Oficio | Furgo Libre | `1405313469331346` | Idea |
| The Electrical Controls Guide | Energy Profitable | `720903437767543` | Idea · 🟠 observar |
| Griffbereit | Griffbereit | `1395192210344917` | Idea |
| Kit Comptable Pratique / Kit Contabile Pratico | Amélie Boissieu · Giulia Ferraresi | `1363004406903385` · `1299765756564104` | Idea |
| Klarordner | Plainleaf Publishing | `1391989857327505` | Idea |
| Leave It Sorted | Leave It Sorted | `1273987602462473` | Idea |
| Lo Spagnolo in Mappe | Lingua Chiara | `1034177656443347` | Idea |
| Manual Prático do Eletricista Residencial | Packs & Moldes Pro | `1227856100409706` | Idea · 🟠 vigilancia |
| Planul Hashimoto 21 | Verde Guides | `1413675531823485` | Idea · oferta no validada |
| Relief On Every Plate (recetario: nicho excluido) | Relief On Every Plate | `1191202924084648` | Idea |
| The Resource Lab | The Resource Lab | `1123744187496255` | Idea |
| 200+ Visuelle Lernkarten Pflege | Gracie Williams | `1316868038177272` | Idea |
| Huerta en Casa | **producto propio de Carlos** | — | Testeando |

## 8. Prioridades que ya marcó el cerebro (para elegir nodos)

- **Destinos de mayor ticket primero**: 🇺🇸 🇬🇧 > Europa occidental > Latam (Latam va último
  como destino **por ticket, no por demanda**).
- Nichos con demanda validada: **profesiones** (material listo para docentes, contadores,
  enfermería; preparación de examen/oposición), **herencia y papeles** (ordenador de papeles
  rellenable), **cuadernos ilustrados** (formato), **idiomas en PDF** (🟢, pares de lenguas
  libres), **movilidad deportiva**.
- Los re-conteos con fecha del cerebro **no los hace la nube**: son a pedido de Carlos.

<!-- regla:keywords-y-reconteo -->
#### 🔁 Cuándo vuelve una keyword y cuándo se re-cuenta (Carlos, 2026-12-22)

> *«Ninguna keyword de exploración se repite antes de 15 días; las nunca usadas van primero y las que dieron cero no vuelven. Cerca 🟡 y vigilancia 🔵 se re-cuentan a los 3 y 7 días. La regla manda sobre el plazo de 7 días de las guías viejas, y cada corrida deja registradas las keywords usadas con su fecha para poder aplicarla.»*

- **Orden de la exploración:** nunca usadas → las que ya cumplieron su plazo, la más vieja primero. Las demás se saltean.
- **Plazo:** 15 días si la última vez trajo alguna página con 10+ activos. **3 días si trajo anuncios pero ninguna página con 10+**
  (Carlos, 2026-12-22: *«Vuelve a revisar a los 3 dias»*).
- **Cero** = no trajo ningún anuncio activo («cero activo»). Traer anuncios pero ninguna página con 10+ no es cero.
  Lo que no vuelve es la keyword; el país y el nicho siguen abiertos, y se buscan con otras palabras.
- **🟡 y 🔵:** dos re-conteos, a los 3 y a los 7 días de la medición que las dejó ahí. Observación y ✅ siguen cada 3 días.
- **No cambia:** la vara de 7+ días de cada anuncio, ni los 7 días sin repetir un nodo de la cola.
- **Registro obligatorio al cerrar cada corrida**, una fila por keyword con su fecha. PC: `Cerebro/wiki/cazas/keywords-usadas.csv`, con
  `scripts/keywords.py` (`filtrar` antes de buscar, `registrar` al cerrar). Nube: `cazas/semillas-usadas.md`.
<!-- /regla:keywords-y-reconteo -->

## 9. Cómo se eligen las keywords — 5 motores (Carlos, 2026-11-29; PC y nube)

**Rinde más buscar alrededor de lo que ya ganó que buscar mucho.** Medido sobre 709 semillas: al azar,
0,7-1,6 % de «pasa»; perforando un nicho que ya dio algo, 10 %. Por eso cada corrida son **20 keywords**
(no 40), repartidas así (detalle operativo en `NUBE.md` §7, Etapa 1):

| Motor | Keywords | Qué busca |
|---|---|---|
| 1. Espejo | 3 | El mismo ganador en un mercado donde todavía no apareció |
| 2. Tema vecino | 2 | El mismo molde ganador sobre un tema de al lado (carrera, profesión, examen, momento de vida) |
| 3. Vocabulario del ganador | 1 | Las palabras que repiten los anuncios sobrevivientes («in pictures», «Mapped™», «6 volumes + 5 bonuses») |
| 4. Red de operadores | 2 | SKUs nuevos y dominios hermanos de operadores conocidos |
| 5. Exploración | **12** | Territorio nuevo (`semillas.md`), **nunca en un molde que ya ganó** |

**Los moldes que más ganaron hasta hoy (38 tarjetas):** material de estudio visual de carrera, profesión o
examen (mapas mentales, fichas, atlas, «ilustrado»: ~25) · kit de papeles de un momento de vida (executor
kit, ordenador de papeles) · planos para construir (van, granja, ahumador) · idiomas en mapas.

**60 keywords de exploración por día entre las 5 sesiones** (Carlos: «No quiero que el método nos encierre en
el mismo molde»). Los moldes de arriba **no se exploran**: se trabajan con los motores 1 a 4. Una página que pasa
con un molde fuera de esta lista es **🆕 molde nuevo** y se suma acá en el próximo barrido Opus.

El reparto lo cambia **solo Carlos**, mirando el tablero semanal de motores (`NUBE.md` §7, Etapa 2.6), que
incluye una alarma si en la semana no apareció ningún molde nuevo.

## 10. Fábrica de keywords — los 14 idiomas tienen lista (Carlos, 2026-11-29; Asia el 2026-12-01; PC y nube)

Las 6 keywords de la fábrica que lleva cada corrida en exploración (y las «vecino» del motor 2) salen de
`semillas.md` §5. Las arma Opus en la PC, a pedido de Carlos («armá keywords nuevas»), con Google Trends
sembrado con un tema concreto, el calendario de exámenes y el revisor nativo. Hoy hay **850**:

| Tanda | Idiomas | Keywords |
|---|---|---|
| 1 | EN · PT · FR · IT | 148 |
| 2 | ES · DE · NL · RO · PL · CZ · HU | 166 |
| Refuerzo | RO · PL · CZ · HU (el Este tiene 93 de exploración) | 51 |
| ASIA 1 y 2 | JA · ZH-TW · KO (2026-12-01; 46 de exploración, 71 vecino, más 65 huellas en §1) | 117 |
| ASIA 3 | JA · ZH-TW · KO (2026-12-01; nichos con demanda probada: material para profesionales) | 368 |

**Reglas de la fábrica desde el 2026-12-25 (Carlos: «Sí, cambiala» en la PC, «Sí, pasalas» en la nube):** palabra de formato nativa, de 2 o
3 palabras, copiada de anuncios vivos; prueba de 10 por idioma antes de armar el resto. Detalle en `prompts/fabrica.md` §2. Las 12 de
exploración de cada corrida diaria y su reparto no cambian.

**Cuando armes vos una keyword** (huella, molde × tema, momento), evitá lo que el revisor sacó en la fábrica.
Esto trae servicios, apps o productos físicos en vez de un infoproducto:
- trámites que hace una gestoría, un contador o un abogado (altas de autónomo, impuestos, recursos,
  prestaciones);
- alquiler turístico, vender una casa y emigrar (inmobiliarias, agencias, ofertas de empleo);
- genealogía (MyHeritage, Ancestry);
- escáneres OBD, atlas de libro, hongos e instrumentos (producto físico);
- vender en Vinted o Wallapop (la propia app);
- tests oficiales gratis (teórico de manejo, ciudadanía, dron A1/A3);
- «<hobby> para principiantes» (tiendas);
- meditación y running (apps y contenido gratis);
- cursos de oficio acreditados.

**Un sufijo salva la keyword:** «modelo», «Muster», «curso … online», «preguntas», «PDF / imprimible».
Si una keyword de §5 trae eso igual, anotala en el RAW con su veredicto y en `log-nube.md`. La próxima tanda
de la fábrica la corrige.

**Para mirar en las primeras corridas:**
- `businessplan schrijven`
- `edukacja domowa`
- `szkoła rodzenia online`
- `szakmai irányító vizsga`
- las `oposiciones` (traen academias)
