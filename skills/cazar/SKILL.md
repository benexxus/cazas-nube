---
name: cazar
description: Busca productos winner en Facebook Ads Library en 25 mercados (🇺🇸 🇬🇧 🇨🇦 🇦🇺 · 🇧🇷 · 🇨🇴 🇲🇽 🇪🇸 🇨🇱 🇵🇪 · 🇮🇹 🇫🇷 🇩🇪 🇵🇹 🇦🇹 🇨🇭 🇳🇱 🇧🇪 · 🇷🇴 🇵🇱 🇨🇿 🇭🇺 · 🇯🇵 🇹🇼 🇰🇷) y te trae los mejores anunciantes (10+ ads de una misma oferta que llevan 7+ días corriendo en el país cazado). Usar cuando el usuario dice "cazar", "buscar winner", "buscar whales", "analizar nicho" o "espiar ads".
---

# Cazar winners en Ads Library

Skill autónoma. El argumento es el **nicho o keyword** a investigar (ej: "recetas keto", "IA para abogados"). No depende de ninguna otra skill ni de carpetas previas: corre sola y devuelve la shortlist en el chat (y guarda un `.md` si el usuario quiere).

## Qué hace por defecto

1. **Barre 25 mercados, los mismos que la nube** (Carlos, 2026-11-29; **ASIA** sumada el 2026-12-01), en seis bloques:
   **EN** 🇺🇸🇬🇧🇨🇦🇦🇺 · **BR** 🇧🇷 · **ES** 🇨🇴🇲🇽🇪🇸🇨🇱🇵🇪 · **EU** 🇮🇹🇫🇷🇩🇪🇵🇹🇦🇹🇨🇭🇳🇱🇧🇪 ·
   **ESTE** 🇷🇴🇵🇱🇨🇿🇭🇺 · **ASIA** 🇯🇵🇹🇼🇰🇷. Idiomas: inglés, portugués, español, italiano, francés, alemán,
   neerlandés, rumano, polaco, checo, húngaro, japonés, chino tradicional y coreano. Si Carlos pide un bloque o un país, se barre
   solo eso.

> 📌 **Cambio del 2026-11-15, decidido por Carlos: *«Quiero agregar Brasil, Colombia y
> México.»*** Esto **levanta la exclusión del mercado hispano** que la skill traía desde el
> principio —*«NO se generan keywords en español»*— y **revierte la salida de 🇧🇷** del día
> anterior. 🇨🇴 y 🇲🇽 se barren **en español**.
>
> ⚠️ **Lo que esta decisión contradice, para que esté a la vista:** el PDF del mentor dice
> *«mundo hispano fuera como destino, hoy solo fuente de referentes»*
> (`RAW/cazas/2026-11-11-inteligencia-externa.md`), y 🇧🇷 salió ayer por ruido —124 anuncios
> con 0 sobrevivientes—. **Vale la decisión de Carlos**, y queda anotado que la contradice.
>
> **Lo que NO se definió:** si 🇨🇴 y 🇲🇽 son solo **fuente** (se saca el ángulo, no se lanza
> ahí) o también **destino** (se vende ahí). Hasta que Carlos lo diga, se barren y se
> reportan como cualquier mercado, **anotando el ticket en moneda local** — que en Latam es
> de US$ 5-15 contra los 30-109 de 🇺🇸🇪🇺, así que la economía de la oferta cambia.
2. Agrupa los resultados por anunciante y cuenta cuántos ads activos tiene cada uno.
3. Se queda con los **winners duros**: **10+ ads que llevan 7+ días corriendo sobre LA MISMA OFERTA** (no por anunciante), contados **en el país cazado**, igual en todos los mercados. Los ads creados hoy no cuentan. Con 7-9 queda **cerca** y con 4-6 **en vigilancia**: no se descarta ni se entrega, se fija fecha de re-conteo.
4. Les pasa el **gate de 5 filtros** (A marca personal · A-bis marketplace de expertos · B embudo · C back-end · **D entregable**) más dos chequeos fijos (**WhatsApp afuera** y **local, no escala**) y descarta sin piedad lo que no podamos producir ni escalar.
5. Los rankea por señales de escala y te devuelve la shortlist con link a la landing, cantidad de ads, antigüedad, el ángulo y **qué habría que producir para replicarlo**.
6. **Cosecha los descartados** (Paso 4): ángulos, avatares, huecos geográficos, huecos de formato, anclas de precio y keywords probadas. Una caza sin candidatos modelables no es una caza fallida.

## Nichos excluidos (local y nube, Carlos 2026-11-29)

**Neurokids · recetarios · manualidades · actividades para adulto mayor.** No se generan keywords
de estos nichos, no se perforan y no se entregan como candidato aunque pasen la vara. Si una
página mezcla una oferta excluida con otras, se cuentan solo las otras. El ángulo sí se puede
cosechar (Paso 4). **Religioso dejó de estar excluido** el 2026-11-29: se caza como cualquier
nicho.

🟣 **Excepción en Asia (Carlos, 2026-12-03):** en 🇯🇵 🇹🇼 🇰🇷 estos cuatro nichos **se cazan** como
cualquier otro («Asia es un mercado diferente»). Si pasan la vara y el gate, se entregan con la marca
🟣 «excluido en occidente, vende en Asia». En los demás mercados siguen excluidos.

> 🔁 **Esta skill es la misma en la PC y en la nube** (`benexxus/cazas-nube`, `skills/cazar/SKILL.md`).
> Se sincronizó el 2026-11-29 a pedido de Carlos. Lo marcado «solo PC» o «la nube NO» no se aplica allá (el orden fijo del 25-12). Si cambia otro parámetro, cambia en los dos
> lados y en `cazas/nube/CEREBRO.md`. Desde el mismo día barren también **los mismos mercados**
> (22 hasta el 2026-12-01; 25 con ASIA).

## Requisito ⚠️

Usa la herramienta **`ads_library_search` del conector oficial de Meta** (el de Facebook — NO un MCP de terceros). Tenés que tenerlo **instalado** y con al menos una cuenta de ads activa en la sesión. Si está diferida, cargarla con ToolSearch.
- Es **solo lectura**: no toca tu cuenta ni crea nada → cero riesgo de baneo.
- **Fallback sin conector**: si no lo tenés instalado, hacé la caza a mano en `facebook.com/ads/library` (Chrome MCP o captura de pantalla) con los mismos filtros y la misma lectura de señales. Más lento, pero funciona.

También se usa el **navegador (Browser MCP o Chrome MCP)** para el Paso 3 · Filtro B: entrar al embudo de cada candidato y verificar que sea una VSL/TSL/checkout real. Sin navegador no se puede cerrar la verificación de embudo → avisar y no dar candidatos por válidos.

## Paso 1 — Barrido en los 25 mercados

<!-- regla:brasil-solo-fuente -->
**🇧🇷 Brasil es solo FUENTE, no mercado de venta** (Carlos, 2026-12-12: *«Brasil por ahora no va como
mercado de venta para nosotros tampoco»*). Se sigue barriendo y cazando ahí —es la cuna de las olas
low-ticket y muestra lo que después llega a los demás—, pero **no se lanza ningún producto en 🇧🇷**:
`pais-supremo` no lo propone, el hueco de arbitraje ④ no lo cuenta como destino y no entra en la
prioridad de destino. No es un descarte del país ([[ningun-pais-se-descarta]]): se sigue midiendo, y
es «por ahora»: solo Carlos lo cambia. *Fuente única: la skill `cazar`; las copias las escribe
`scripts/bloques.py`.*
<!-- /regla:brasil-solo-fuente -->

⚠️ La tool **solo permite INCLUIR países, no excluirlos**. El mercado se elige con dos palancas: (a) keywords en el idioma de cada mercado y (b) la lista de países del bloque.

Llamar a `ads_library_search` con:
- `search_terms`: **una** keyword o frase por llamada (es el texto del creativo). Para probar N variaciones → N llamadas. Correr 3-5 variaciones del nicho **por idioma**.
- `countries`: **un país por llamada, solo los países del idioma de esa keyword** (nunca una keyword italiana en Alemania):

| Bloque | Idioma → países |
|---|---|
| EN | inglés → `US` `GB` `CA` `AU` |
| BR | portugués → `BR` |
| ES | español → `CO` `MX` `ES` `CL` `PE` |
| EU | italiano → `IT` `CH` · francés → `FR` `BE` `CH` · alemán → `DE` `AT` `CH` · portugués → `PT` · neerlandés → `NL` `BE` |
| ESTE | rumano → `RO` · polaco → `PL` · checo → `CZ` · húngaro → `HU` |
| ASIA | japonés → `JP` · chino tradicional → `TW` · coreano → `KR` (nunca chino simplificado) |

  En 🇨🇭 y 🇧🇪 conviven idiomas: leer el idioma de cada creativo y contar la oferta en el idioma en que se vende. Omitir `countries` solo para un barrido global.

> 🌎 **🇧🇷 🇨🇴 🇲🇽 entran al barrido — decisión de Carlos, 2026-11-15.** Revierte la salida de
> 🇧🇷 del 14-nov y suma los dos mercados hispanos grandes. **Idiomas: portugués para 🇧🇷,
> español para 🇨🇴 y 🇲🇽.**
>
> ### ⚠️ Cómo se leen Latam y el Este, que no es como el bloque inglés ni Europa occidental
>
> **El CPM es mucho más bajo, así que todos pueden testear y la Library se llena de
> testers.** Es normal que el volumen de anunciantes sea **3-10×** el de 🇺🇸 o 🇩🇪 sobre el
> mismo nicho, con casi todos en churn. **Mucho volumen con 0 sobrevivientes no es demanda
> validada: es timing** — dice «este nicho está estallando ahora», no «acá hay un winner».
>
> **Caso medido (2026-11-14):** `atividades para idosos para imprimir` 🇧🇷 devolvió **124
> anuncios de ~16 anunciantes**, todos nacidos en 5 días y **0 sobrevivientes entre los 50 de
> mayor entrega**. El mismo nicho en 🇺🇸 daba 11 anuncios y un candidato con 16
> sobrevivientes. **Se cuenta igual que siempre —sobrevivientes, por oferta y país—, pero
> esperá separar más ruido.**
>
> **Dos filtros se vuelven más importantes acá:**
> - **Filtro A:** lo que escala suele ser **marca personal** (Roberto Dumont, Ivone
>   Rodrigues, Luana S, Bruna Abreu, Personal Sênior Brunna Barbati, Maria José — todos de
>   ese barrido).
> - **Filtro B:** abunda el **lead-gen por WhatsApp** en vez de checkout
>   (*«Digite Fichas Que eu te mando!»*, *«RECEBE AGORA NO WHATSAPP»*).
>
> **🇧🇷 sigue siendo el mercado FUENTE**: la cuna de las olas low-ticket. El barrido brasileño
> dice qué está por llegar a los demás. Dio candidatos reales:
> [[50-aulas-prontas-de-libras]], *Arquiteta Clara Finelon* (7 sobrevivientes a 21,8 d),
> *Marli Rocha*.
>
> **Ancla de precio a esperar:** R$ 9,90-37 en 🇧🇷. En 🇨🇴 y 🇲🇽 sin medir todavía — anotarla
> en moneda local la primera vez.
- `ad_active_status`: `ACTIVE` (default de caza; usar `ALL` si querés ver también los que pausaron).
- `limit`: hasta 50.
- `advertiser_request`: el pedido del usuario con sus palabras (ej: "cazá recetas keto").

### 🚪 Orden fijo de la caza en la PC: primero, operadores nuevos (Carlos, 2026-12-25; en la nube, solo la zona EN desde el 26-12)

> *«Pero quiero encontrar cosas nuevas, quiero encontrar tambien nuevo operadores, por estamos mirando siempre el mismo circulo.»* · *«Sí, hacela así»* · *«Sí, dejalo fijo»*

**En la PC manda este orden sobre el reparto de los 5 motores**, que queda para la nube y para cuando Carlos pide un nicho, un país o un
idioma puntual (ahí manda su pedido).

1. **Meta: 10 productos por caza, y solo cuentan los de operadores nuevos** (página u operador sin ficha en el cerebro). Los productos nuevos de
   operadores conocidos se entregan aparte y no suman.
2. **Primero, 30 búsquedas fuera de Impultienda:** keywords nunca usadas (`ganadoras.py dup` = NUEVA), **formato + tema** (`budget
   spreadsheet`, `couples workbook`), en temas que no sean estudio ni profesiones. **18 de las 30 en inglés** (la proporción de 12 de cada 20),
   las otras en los demás idiomas.
3. **Después, Impultienda en 3 países, solo páginas nunca vistas** (ver «Barrido por plataforma»).
4. **Operadores conocidos: una vez por semana**, en la primera caza de la semana. Ahí van también las keywords de la lista única que cumplieron
   15 días, porque casi siempre traen páginas ya vistas.
5. Contar, abrir landings, gate, original o clon, score y guardar, como siempre. **La vara no baja para llegar a 10:** si salen 8, se
   entregan 8 y se dice. El informe dice siempre cuántos operadores son nuevos.

**Zona EN de la nube (Carlos, 2026-12-26: «Sí, como en la PC»):** corre este mismo orden todos los días, adaptado: 30 keywords en inglés, 4 de `impultienda` + formato (sin filtro de fecha) y los conocidos solo los lunes; detalle en `cazas/nube/prompts/en.md`. Las otras 5 zonas siguen con los 5 motores.

En la PC sigue siendo **a pedido**: no corre sola. Primera corrida (25-12): 6 operadores nuevos, más 2 de la prueba anterior; sirvieron 4 de las 30 keywords, todas en inglés.

### 🎯 Cómo se eligen las keywords — 5 motores (Carlos, 2026-11-29; en la PC, desde el 25-12, manda el orden fijo de arriba)

**Rinde más buscar alrededor de lo que ya ganó que buscar mucho.** Medido sobre 709 semillas de la
nube: las keywords al azar dieron «pasa» en el 0,7-1,6 % de los casos; perforar un nicho que ya dio
algo, en el 10 %. De 38 tarjetas, unas 25 son el mismo molde. Por eso se busca con **20 keywords**,
repartidas así (8 alrededor de lo que ganó y **12 de exploración**):

| Motor | Keywords | Qué busca | Cómo se arma |
|---|---|---|---|
| **1. Espejo** | 3 | El mismo ganador en un mercado donde todavía no apareció | Molde + tema del ganador en el idioma nativo del mercado faltante |
| **2. Tema vecino** | 2 | El mismo molde ganador sobre un tema de al lado | Carrera, profesión, examen o momento de vida contiguo (atlas de fisioterapia → odontología → veterinaria) |
| **3. Vocabulario del ganador** | 1 | Otros operadores con la misma receta de copy | Las palabras que repiten los anuncios **sobrevivientes**: patrón del nombre («in pictures», «Mapped™»), estructura de oferta («6 volumes + 5 bonuses», «pago único») |
| **4. Red de operadores** | 2 | SKUs nuevos y hermanos de operadores conocidos | Nombres de producto, subdominios del mismo dominio, `impultienda` + tema |
| **5. Exploración** | **12** | Territorio nuevo | Huellas de formato, molde × tema, momentos de vida |

**En la PC, cuando Carlos pide «cazá X»:** el nicho X es la materia prima. Se arman 5 keywords
nativas de X por idioma del bloque pedido, y apenas aparece una oferta que pasa se corren sobre ella
los motores 1 a 3 (espejo en los otros mercados, temas vecinos y su vocabulario). La exploración
queda para cuando X no da nada.

**🇺🇸 Inglés primero en la PC (Carlos, 2026-12-23):** *«Y las que esta en ingles quiero que las use mas a partir de
ahora. Porque es de donde mas quiero buscar productos ganadores»*. **12 de cada 20 keywords de las cazas en la PC van en
inglés** (🇺🇸 🇬🇧 🇨🇦 🇦🇺) y las otras 8 en los demás idiomas (aprobado: «Sí, las dos cosas»). El reparto por motores no
cambia. Con el orden fijo son 18 de 30, todas nuevas; las de la lista única (`ganadoras.py lista EN`) van en la pasada semanal. Si Carlos pide un país o un idioma puntual, manda su pedido. **La nube no cambia:** ya tiene su corrida diaria EN.

**Los moldes que más ganaron hasta hoy:** material de estudio visual de carrera, profesión o examen
(mapas mentales, fichas, atlas, «ilustrado») · kit de papeles de un momento de vida · planos para
construir · idiomas en mapas. Cada keyword corrida se anota con su motor; el reparto lo cambia
**solo Carlos** con el tablero semanal (ver §En la nube).

**Contra el encierro en un molde** (Carlos, 2026-11-29: «Quiero descubrir cosas nuevas y
diferentes»): las **12 de exploración** nunca caen en un molde que ya ganó ni en un tema que ya es
nodo; se reparten **8 de la lista única** (las que ya trajeron productos y cumplieron 15 días; ver «La lista
única») · 2 molde × tema · 2 momentos de vida. Si la lista no llega a 8, se completa con combinaciones nuevas,
cambiando de grupo de temas cada corrida. Las de la lista pueden caer en un molde que ya ganó: por eso están ahí. **Un espejo que da cero es un hueco** para
lanzar ahí, no una búsqueda fallida. Una oferta que pasa con un molde fuera de la lista lleva
**🆕 molde nuevo** y desde ahí alimenta los motores 1 a 3. Es el reparto de las 6
sesiones de la nube; en la PC manda el orden fijo.

<!-- regla:keywords-y-reconteo -->
#### 🔁 La lista única: qué keywords se buscan y cuándo vuelven (Carlos, 2026-12-22 y 2026-12-25)

> *«Elimina toda la keywords que no funcionaron o no han traido nada. El cebro y la nube deben tener toda la informacion sincronizada, para ograr cazas mas efecctivas, solo deben quedar las palabras que han traido productos.»* (25-12)

- **Una sola lista, igual en la PC y en la nube:** `keywords-ganadoras.csv` (PC: `Cerebro/wiki/cazas/`; nube: `cazas/nube/`). Solo tiene
  keywords que trajeron un producto, con su zona, sus países y la página que trajeron.
- **Vuelve a los 15 días**, la más vieja primero: `scripts/ganadoras.py lista <ZONA>`.
- **La que no trae un producto se descarta en la primera búsqueda**, haya traído cero o anuncios que no sirven. Reemplaza el «volver a
  revisar a los 3 días» del 22-12. No se pierde nada: las ofertas 🟡 y 🔵 se re-cuentan por página, no por keyword.
- **`keywords-descartadas.txt` no se lee ni se busca.** Solo la usa el script para no volver a inventarlas. Antes de buscar una keyword
  nueva: `scripts/ganadoras.py dup`; si sale DESCARTADA, se cambia. Lo descartado es la keyword; el país y el nicho siguen abiertos.
- **🟡 y 🔵:** dos re-conteos, a los 3 y a los 7 días de la medición que las dejó ahí. Observación y ✅ siguen cada 3 días.
- **No cambia:** la vara de 7+ días de cada anuncio, ni los 7 días sin repetir un nodo de la cola.
- **Al cerrar cada corrida:** una fila por keyword con su fecha (PC: `keywords.py registrar`; nube: `cazas/semillas-usadas.md`) y después
  `scripts/ganadoras.py cerrar`, que suma las que trajeron producto y descarta las demás. La PC deja las dos copias iguales con
  `ganadoras.py unir Cerebro/wiki/cazas <clon>/cazas/nube`, antes y después de cazar, y push.
<!-- /regla:keywords-y-reconteo -->

### 🏭 Fábrica de keywords (en la PC a pedido: «armá keywords nuevas»; en la nube, los sábados)

> La versión de la nube está escrita desde el 2026-12-03 para los sábados a las 10:00 (Madrid), **pero su rutina todavía no
> está creada: al 2026-12-25 nunca corrió.** Usa
> `cazas/nube/prompts/fabrica.md`: repone los 3 idiomas con menos de 20 keywords de exploración sin
> usar. Stock y repetidos con `python3 cazas/nube/stock_fabrica.py` (y su modo `dup`); en la PC
> conviene usar el mismo script en vez de leer los archivos enteros.

La fábrica agrega keywords **nuevas** en `cazas/nube/semillas.md` §5, que quedó vacía en la limpieza del 2026-12-25: las tandas
viejas ya se probaron, y las que trajeron productos están en la lista única. Se rehace cuando Carlos la pide.

**📐 Cómo se arma cada keyword (Carlos, 2026-12-25: *«Sí, cambiala»*; en la nube, *«Sí, pasalas»*).** Sale de la caza grande, 5.244 búsquedas:
   - **Palabra de formato nativa, sola o con un tema** (`quick reference`, `<tema> illustrated`). Trajeron una página con 10+ anuncios de
     7+ días: formato 23 de cada 100 búsquedas · exploración 7 · tema vecino 5 · banco traducido 3.
   - **2 o 3 palabras, nunca 4.** En 🇺🇸: con 2, 8 de 27 · con 3, 19 de 145 · con 4 o más, 4 de 220.
   - **Se copia de los anuncios vivos, nunca se traduce ni se arma por combinación.** `<tema> illustrated guide / handbook` dio 5 de 95.
   - **Probar 10 por idioma antes de armar más.** Si menos de 5 traen anuncios, se cambia el molde y no se siguen armando.
   - **Se cuentan operadores distintos, no solo aciertos:** las 260 keywords que sirvieron llevan a 83 páginas. Las 12 de exploración de
     cada 20 no cambian: las de formato van en sus lugares de «molde × tema».
   - **Inglés primero.**
   - **Moldes que traen anuncios:** `study cards`, `visual guide`, `cheat sheet`, `one-page maps`. **No rinden:** `visual handbook`,
     `illustrated handbook`.
   - **Primera prueba (25-12, inglés, 🇺🇸 🇬🇧): 10 de 10 trajeron anuncios.** Descubrió la que nombra el formato (`one-page maps`: un operador
     nuevo); `<tema> illustrated` trae sobre todo fábricas ya conocidas. Si el revisor y los anuncios vivos no coinciden, manda el anuncio.

1. **Fuentes, en este orden:**
   - los textos de los anuncios vivos de los que pasaron la vara: cómo nombran el formato;
   - calendario de exámenes, concursos y trámites con fecha;
   - Google Trends (`firecrawl-trends` → `trends/related_queries`, últimos 3 meses), **sembrado con un tema o
     molde concreto**: `apostila pdf` 🇧🇷 dio concursos con fecha, y `printable pdf` 🇺🇸 dio solo plantillas
     gratis de temporada;
   - profesiones reguladas por país;
   - cruces nuevos (profesión × problema, tema × momento de vida);
   - catálogos de operadores ganadores;
   - vocabulario nativo.
   Las sugerencias del buscador de Etsy no aportaron nada.
2. **Filtro de potencial — entra con 3 de 5:**
   - alguien paga por resolverlo;
   - hay urgencia o fecha;
   - se produce como PDF, guía o plantilla;
   - no es un nicho excluido ni un molde que ya ganó;
   - se busca en 2-3 palabras nativas (esta es obligatoria desde el 2026-12-25).
   **No pasan** (el revisor sacó 62 de 222 en la segunda tanda por esto):
   - trámites que hace una gestoría, un contador o un abogado: altas de autónomo, impuestos, recursos y prestaciones;
   - alquiler turístico, vender una casa y emigrar: traen inmobiliarias, agencias y ofertas de empleo;
   - genealogía: la dominan MyHeritage y Ancestry;
   - escáneres OBD, atlas de libro y hongos: son productos físicos;
   - vender en Vinted o Wallapop: trae anuncios de la propia app;
   - tests oficiales que son gratis (teórico de manejo, ciudadanía, dron A1/A3);
   - «<hobby> para principiantes» (música, ajedrez, dibujo): trae tiendas del producto físico;
   - meditación y running: trae contenido gratis y apps;
   - cursos de oficio acreditados (nóminas, despachante en el Este): son formaciones largas y caras.
   Un sufijo puede salvar una keyword: «modelo», «Muster», «curso … online», «preguntas» o «PDF / imprimible»
   la llevan hacia el producto.
3. **Se cruza contra lo ya probado** con `scripts/ganadoras.py dup`: solo siguen las NUEVA.
4. **Cada keyword se marca** «exploración» (tema o molde nuevo) o «vecino» (exámenes y concursos con fecha
   sobre el molde de estudio que ya ganó: van al motor 2, no a exploración).
5. **Revisión nativa con el agente revisor-traducciones** antes de cargarla.
6. **Prueba de 10** en la Library web (anuncios creados hace 7+ días, un país por búsqueda) y registro con `keywords.py`. Recién con 5 o más
   que traigan anuncios se arma el resto y se hace el push a la nube.
   En la nube no hay navegador: la prueba va por la API (`cazas/nube/prompts/fabrica.md` §2).

Costo de referencia: unos 5 créditos de Firecrawl por consulta a Trends. La tanda de 4 idiomas usó 16 consultas y la de 7 usó 20.

> 🌍 **Los 25 son los mismos que barre la nube**, una rutina por bloque (EN · BR · ES · EU · ESTE · ASIA).
> Lo dicho arriba para 🇧🇷 🇨🇴 🇲🇽 vale igual para 🇪🇸 🇨🇱 🇵🇪 y el Este: **mucho volumen con 0
> sobrevivientes es timing, no demanda**, y pesan más los Filtros A y B. El rumano comparte raíces
> con IT/ES/PT y trae creativos de esos mercados. Precios en lei, złoty, coronas y forint (o EUR):
> la moneda no dice el país del operador.

> 🌏 **Cómo se lee ASIA (barrido de prueba en Japón, 2026-12-01).** Las apps de mini-dramas
> (DramaBox, NetShort y sus clones, títulos con «（吹き替え）») ensucian casi cualquier keyword: se
> ignoran y se busca angosto. Lo local vende casi todo por **LINE** (Corea: **KakaoTalk**), con
> lectura o consulta gratis → sitio pago: **cuenta como WhatsApp, descarte sin excepciones**. Lo que
> sí pasó fue el molde de estudio para profesiones de un operador extranjero (Northpage
> `109412195383990`, Impultienda en yenes): el **espejo** de los ganadores es el motor que más rinde.
> En Firecrawl, `location` con el país: algunos sitios japoneses bloquean visitas de afuera.

Generar keywords por 5 ejes (**en el idioma nativo del mercado, nunca traducidas palabra por palabra del inglés**): **formato** (ebook, guia, template, kit, método, protocolo...), **disparadores de compra impulsiva**, **footprints técnicos**, **keywords del nicho traducidas al idioma destino** y **footprints de formato PDF** (ver abajo).

**Reglas de barrido que salieron de las cazas (local y nube):**
- **El matcher es AND por token:** cada keyword de 2-3 palabras como máximo. Una frase de 4-5 palabras da casi cero por construcción. No agregarle `pdf`, `guide` ni `template` salvo que sea parte del molde (`<tema> in pictures`, `<tema> mind maps`).
- **No se puede cazar por plataforma de cobro.** `hotmart`, `kiwify`, `digistore24`, `whop.com`, `myshopify.com`, `pay.hotmart.com`, `pay.kiwify.com.br` son **keywords contaminadas**. La excepción es **`impultienda`**: cada tienda vive en `<tienda>.impultienda.ar` y el nombre aparece en el anuncio. Tampoco sirven los símbolos de precio (`9,90 €`, `S/ 29.90`): el buscador los ignora. **Tampoco los dominios de hosting ni las frases de precio o entrega** (probado el 2026-11-30 en 🇧🇷): `vercel.app` trae ~25 mil anuncios mezclados (tiendas, belleza, apps) porque el buscador parte `vercel` y `app`; `pague uma vez` trae dramas cortos y apps. Por la misma razón no se cargan (sin probar una por una) `lovable.app`, `netlify.app`, `gamma.site` ni `somente hoje`.
- **🧹 Barrido por plataforma con filtro de fecha (solo PC, desde el 2026-12-22; Carlos: «Sí, hacelo»).** El conector muestra solo los 50
  anuncios más nuevos: con `impultienda` 🇵🇱 eran ~3.475 activos y los 50 tenían menos de un día. La Library web sí deja pedir **solo lo
  creado hace 7+ días, con lo de más impresiones primero** (~1.400). Va **un país por vez**, con el script de siempre:
  `python -I scripts/reconteo-navegador.py salida.json --hoy <AAAA-MM-DD> --tope 250 --pestanas 1 "PL~impultienda~..2026-12-04" "PL~impultienda~2026-12-05..2026-12-15"`
  - Devuelve las páginas con su `page_id` real. **Son pistas, no conteos:** cruzarlas contra el cerebro, contar las nuevas por `page_id` + país
    (Paso 2) y recién ahí el gate (Paso 3). No ve lo de la última semana, así que nunca da el «total activos».
  - Contar un creativo solo si está en un idioma del país (regla de abajo): en 🇵🇱 aparecen muchos en español, italiano y turco.
  - Sirve con plataformas que ponen su nombre en el dominio (`impultienda`). Con `pay.hotmart.com` y `lovable.app` dio ruido (22-12).
  - El `page_id` sale de los datos de Meta. El número del link de la tarjeta (`6158…`, `6159…`) es del perfil y al contar da 0.
- **El cero no descarta.** Antes de decir que un nicho no da en un mercado hacen falta: (a) 4-5 keywords nativas, (b) un nivel de subnichos por avatar, materia o formato, y (c) repetir con `ALL`, que distingue un hueco de un cementerio. Antes de eso es «barrido superficial». En húngaro, lengua aglutinante, un cero vale todavía menos.
- **Buscar angosto para ver la cola larga.** En nichos con mucho churn la keyword amplia trae 50 anuncios de las últimas 48 h y los sobrevivientes quedan invisibles.
- **Un número grande de resultados no es un nicho ocupado:** mirar cuántos anunciantes distintos hay y si venden lo nuestro (una app puede llenar un barrido entero).
- **Leer el idioma de cada creativo.** Keywords iguales en varias lenguas (`farmacología`, `dietoterapia`, `mindmaps`) inflan el mercado 3-8×, y la moneda no dice el país del operador. Para portugués (🇧🇷 🇵🇹): método, segredo, desafio, renda extra, passo a passo. Para inglés: method, secret, challenge, blueprint, protocol, hack. Para español (🇨🇴 🇲🇽): método, secreto, reto, paso a paso, truco, sistema.

### 🎯 Footprints de formato — sesgar el barrido hacia PDF desde la primera llamada

El Filtro D mata muchos candidatos **después** de gastar llamadas en contarlos. Más
barato: meter el formato en la keyword y que el barrido traiga PDF de entrada. Correr
estos como `search_terms` combinados con el nicho:

| Idioma | Footprints |
|---|---|
| 🇺🇸🇬🇧 | `cheat sheet` |
| 🇫🇷 | `classeur` |
| 🇨🇿 | `pracovní listy` |
| 🇭🇺 | `nyomtatható pdf` · `feladatlapok` · `azonnali letöltés` · `pdf útmutató` |
| 🇯🇵 | `印刷して使える` · `テンプレート集` · `問題集 PDF` |
| 🇹🇼 | `PDF 下載` · `考古題 PDF` |
| 🇰🇷 | `인쇄용 PDF` · `PDF 다운로드` |

> Quedan solo las que trajeron productos (limpieza del 2026-12-25). La lista completa por zona, con su país y la página que trajo
> cada una, es la lista única: `ganadoras.py lista <ZONA>`.
>
> **El formato que más rinde hoy: el «cuaderno ilustrado»** — PDF de 50-92 páginas, una idea
> por página, dibujada («in pictures», «made visual», «in mappe», «în imagini»,
> «illustriert»). Hay decenas de operadores: está en 🟠.

Y los **anti-footprints**: si la keyword del nicho solo trae resultados con `video
lessons`, `masterclass`, `coaching`, `membership` o `subscription`, el nicho está servido
en formato que no es el nuestro → eso **no es un fracaso, es un hueco de formato**
(ver Paso 4).

**El español ya NO se descarta** (cambio del 2026-11-15, ver §1). Un creativo en español cuenta igual que cualquier otro **si cayó en un barrido del bloque hispano** (🇨🇴 🇲🇽 🇪🇸 🇨🇱 🇵🇪). La regla general: **un creativo cuenta solo en un país de su idioma**. El que aparece en un barrido de otro idioma (español en 🇺🇸, rumano en 🇮🇹) es ruido de segmentación, no el mercado que estás midiendo.

De cada ad la tool devuelve: texto del creativo, página, **fecha de creación** y `ad_snapshot_url` (vista visual del ad).

## Paso 2 — Contar el arsenal de cada anunciante

Del barrido salen páginas candidatas. Para cada anunciante prometedor, llamar de nuevo a `ads_library_search` con `page_ids: ["<id de la página>"]` **Y `countries: ["<ISO-2>"]`** → devuelve los ads de esa página en ESE mercado. Con eso se cuenta el arsenal real y la longevidad de cada ad.

> ⛔ **`page_ids` SIN `countries` es un error, no un atajo.** Sin filtro de país la tool devuelve el arsenal **global** de la página, que puede ser 3-4× el del mercado que estás cazando — y el link de Ads Library que después entregás SÍ va filtrado por país, así que el número y el link describen cosas distintas. Caso real (caza Colombia, 28-ago-2026): *Hijos con Carácter* dio **42 ads sin filtro y 13 con `countries:["CO"]`**. Se reportó 42, Franco abrió el link y vio otra realidad. **El conteo y el link se hacen sobre el mismo país, siempre.**

> 📌 **Anotar SIEMPRE dos datos por candidato: el `page_id` y el país donde está anunciando.** Los dos son obligatorios para armar el link de Ads Library que va en el output (ver §Output). El `page_id` viene en cada resultado de la tool; el país sale del `countries` de la búsqueda que lo trajo (y se confirma con la `currency` del ad: BRL→BR, EUR→IT/FR/DE/PT, GBP→GB, USD→US). Si un anunciante corre en más de un país, anotar el país principal y, si son relevantes, dar un link por país.

**El filtro madre (winner duro) — se mide sobre los SOBREVIVIENTES, no sobre el total:**

Para cada candidato, partir sus ads activos en dos grupos usando `ad_creation_time`:
- **Churn** — creados hace menos de 7 días. **No prueban nada**: son la tanda de hoy.
- **Sobrevivientes** — creados hace 7 días o más y **todavía activos**. Estos aguantaron: nadie deja corriendo una semana lo que no vende.

> 📌 **La ventana es de 7 días**, decidido por Carlos el 2026-11-12: se probó la de 8 el mismo
> día y la descartó porque los números dieron idénticos y no tapaba el agujero. Detalle en
> [[caza-en-ads-library]].

### 🌎 La vara: 10+, igual en todos los mercados (desde el 2026-11-20)

> **Decidido por Carlos el 2026-11-20.** Reemplaza la vara por región (20 / 30) del 15-nov.

| Veredicto | Sobrevivientes (oferta × país) | Qué se hace |
|---|---|---|
| **Pasa** | **10+** | Auditar con el gate de 5 filtros |
| **Cerca** | 7-9 | No se descarta ni se entrega: se fija **fecha de re-conteo** |
| **Vigilancia** | 4-6 | No se descarta ni se entrega: se fija **fecha de re-conteo** |
| Señal | menos de 4 | Una línea de señal, sin re-conteo |

> **Re-conteo (Carlos, 2026-11-23 y 2026-12-22).** Observación y ✅: **hoy + 3 días**. 🟡 y 🔵: **a los 3 y a los 7 días** (ver «Cuándo vuelve una keyword»).
> Al re-contar, la oferta **sigue si conserva 10+ con 7+ días en ese país, sin importar cuántos
> apagó** — nunca un porcentaje: si testeó 50 y dejó 10, esos 10 son los que venden (ganador
> fresco, no falso negativo). Si baja de 10, pasa a Cerca o Vigilancia y arranca sus re-conteos a los 3 y 7 días.

- **Un solo número en todos los mercados.** Ya no hay vara por región.
- **Se reporta el veredicto**: «pasa», «cerca», «vigilancia». El conteo crudo
  (`sobrevivientes / activos`) va en la evidencia del informe, no en la entrega.
- **Las tandas no se piden.** Son un dato de contexto: no aprueban ni tumban un candidato.
- **No cambió:** la ventana de 7 días · el whale (100) · el score completo
  (① 45 d · ② 50+ · ③ 10+ · ④) · **el gate de 5 filtros**.

**El total de activos es contexto, no evidencia.**

> ⛔ **Los sobrevivientes se cuentan por OFERTA, no por anunciante.** Un anunciante que corre varias ofertas distintas —una por avatar, cada una con su landing y su producto— **no acumula**: hay que partir sus anuncios por oferta y contar cada una por separado. Si al partirlos ninguna oferta llega al umbral, **no hay winner**, por más grande que sea el arsenal total.
>
> **Cómo se detecta:** varios dominios o subdominios de destino, varios productos, varios avatares que no se solapan. Agrupar por `ad_creative_link_title` y por dominio de destino antes de contar.
>
> **Y se confirma con la landing abierta (Carlos, 2026-12-05):** *«Es importante revisar las landings para asegurarnos que los operadores no tengan varias ofertas o productos diferentes.»* Un mismo dominio puede vender varios productos. Se hace en la PC (la nube no abre landings) y solo para páginas con **10+ anuncios en total** en el país: si la página entera no llega a 10, ninguna oferta suya pasa. **Una visita por landing**, que sirve también para el gate y para el link del informe — ver «Re-conteo en la PC».
>
> **Caso real (caza profesiones, 5-nov-2026):** *The Ascent Club* 🇺🇸 se entregó como **candidata A con ~160 anuncios activos y 38 días de longevidad**. Pero esos 160 estaban repartidos entre **~20 verticales** (ajedrez, atletismo, patinaje, lucha, vela, remo, STEM, ESL, terapia ocupacional, breathwork, estudio bíblico…), cada una con su subdominio, su producto y su avatar: **~5-8 anuncios por oferta**, o sea Nivel 1, no whale. **Lo detectó el usuario, no la caza.**
>
> Un anunciante así valida **un modelo de negocio de portafolio** (producción en serie del mismo esqueleto sobre muchos avatares chicos), que es lo contrario de lo que buscamos: **una sola oferta con demanda probada para escalar**. Se archiva por sus ángulos, no se modela.

> ⛔ **El error que este filtro existe para evitar** (caza Colombia, 28-ago-2026): se leyó el filtro como *"¿existe al menos un ad de 7+ días?"* en vez de *"¿cuántos ads llevan 7+ días?"*. Con esa lectura, una página que **recrea todo su arsenal cada mañana** pasa el filtro por un único sobreviviente. Los números reales de esa caza:
>
> | Anunciante | Activos en 🇨🇴 | Sobrevivientes | Veredicto real |
> |---|---|---|---|
> | Megapack de Lectoescritura | 64 | **≥40** (tandas de 10·14·16·29·38·54·63·65 d) | winner |
> | Hijos con Carácter | 13 | **7** | tester |
> | Paquete de Diseños | ~104 | **0** (ninguno pasa las 72 h) | fábrica de churn |
>
> Los tres "pasaban" con la lectura vieja. Solo el primero era real. **Un anunciante con 100 ads activos y 0 sobrevivientes no es un whale: es una página que quema creativos.**

**Cómo se reporta (obligatorio):** siempre `sobrevivientes / total activos` juntos, nunca el total solo. Y si hay pocos sobrevivientes, decirlo aunque el total impresione.

> La tool no filtra por fecha: trae `ad_creation_time` de cada ad → hacer la partición en el análisis. Ojo con el techo de `limit: 50`: si un candidato devuelve 50 resultados, hay más ads que no viste, así que los sobrevivientes que contaste es un **piso**, no el número final — decirlo con "≥".

**Correcciones de método ya pagadas (local y nube):**
1. **El barrido del Paso 1 no da edades.** Sirve para sacar `page_id` y nombres de oferta; los sobrevivientes se cuentan solo en el Paso 2 (`page_ids` + `countries`). El techo de 50 devuelve lo **más nuevo**, así que contar sobre el Paso 1 da ceros falsos.
2. **Tope de 50 → se corta, nunca «indeterminada».** Agrupar los 50 visibles por oferta y hacer una consulta por oferta con `page_ids` + `countries: [un país]` + `search_terms: "<2-3 palabras del nombre del producto>"` (el nombre que se repite en todos sus anuncios, no el gancho). Si sigue en 50, sumar una palabra o cortar país por país y unir las listas sin repetir `id`. Como máximo 3 cortes por oferta. Después de eso el número es **piso (`≥`)**: si el piso ya da 10+, pasa. Si no, se re-cuenta en la Library web con `reconteo-auto.js`.
3. **Dos relojes.** `ad_creation_time` y `ad_delivery_start_time` difieren 1-2 días. Si el veredicto depende de una tanda de 7-9 días, decide el de **entrega**, y si discrepan **gana el que deja al candidato afuera**.
4. **`ALL` sobre todo candidato que llega al gate** (`page_ids` + `countries` + `ad_active_status: ALL`), comparado con `ACTIVE`: las ofertas apagadas son **sus tests fallidos**. Se anotan («dónde ya se probó y falló»).
5. **Zombis y relanzamientos.** La API devuelve como activos anuncios que la web ya muestra apagados ([[api-activo-incluye-zombis]]). Con menos de 50 manda la API, anuncio por anuncio. Con 50 o más, o con sospecha, manda la Library web: cada tarjeta cuenta una vez y las versiones solo como techo. **Alerta de relanzamiento:** si en los últimos 5 días apareció una tanda nueva con el mismo título y su tamaño es al menos el 70 % de los sobrevivientes (apaga lo viejo y sube copias), se marca «⚠️ posible relanzamiento» y se confirma en la web.
6. **Operador vivo:** la página tiene anuncios creados en **3 o más fechas distintas** y **al menos 1 en los últimos 30 días**. Si solo tiene anuncios viejos, es «posible zombi» y no se entrega.
7. **`page_id` que da cero con un anuncio que existe:** la API puede quedarse ciega con una página entera. Se mide en la web. Y el `page_id` de un reel no es el del anunciante.
8. **Ya cazado = señal, no candidato nuevo.** Si el `page_id` ya tiene ficha en el cerebro (o está en `cazas/nube/CEREBRO.md` §7), va una línea con el antes → ahora solo si cambió algo (país nuevo, oferta nueva, cruzó la vara).

## Paso 3 — Filtros anti–falso positivo (OBLIGATORIO antes de rankear) ⛔

Volumen + longevidad NO alcanzan. Un anunciante puede tener 1.000 ads corriendo 3 meses y aun así ser un **falso positivo** para modelar. Antes de meter a cualquier candidato en la shortlist, tiene que pasar estos filtros. Si falla uno, se descarta (o se marca como "no modelable" y se explica por qué).

> ⛔ **Ningún descarte por gate sin la landing abierta** (caso *Pautas Listas* 🇪🇸, 2026-11-22: se tiró como «app» por el copy «Búscalo en la app» y era una guía PDF de 288 páginas con la app de bono, 52 sobrevivientes). Los Filtros A, C y D se cierran **con la landing**, nunca con el texto del anuncio, que solo sirve para sospechar. Si la landing no abre, el candidato queda «por verificar», no descartado.
>
> **El dominio raíz vacío no prueba que no haya landing:** Shopify esconde `/pages/`. La landing se saca **siguiendo el link del anuncio** ([[buscar-siempre-la-landing]]). El handle de la tienda no es marca personal: lo que decide es quién cobra.

### Filtro A — ¿Es una marca personal consolidada? → DESCARTAR
Las marcas personales fuertes (un coach/gurú con nombre propio, cara, autoridad y audiencia ya construida) **rompen la lógica de la caza**. Su infoproducto de entrada de $12-19 es un **tripwire / loss-leader**: no lo corren porque ese front-end sea rentable por sí solo, sino para **capturar comprador y escalarlo por su escalera de valor** (mentoría, high-ticket, comunidad) — ahí está el rédito real. Por lo tanto:
- Su volumen/longevidad valida **la marca y el back-end**, NO que el infoproducto de entrada sea rentable ni escalable de forma standalone.
- **Nosotros no tenemos esa marca ni esa escalera**, así que copiar su front-end nos deja sin el motor económico que lo sostiene → no es modelable.
- **Señales de marca personal a descartar**: nombre de persona como página, misma cara/voz en todos los creativos, autoridad ("como te enseñé", seguidores, prensa), webinar/evento en vivo, "mi método", venta de mentoría/coaching visible en el funnel.

> ⛔ **El Filtro A NO se cierra mirando el nombre de la página y los creativos.** Hay que ir a buscar a la persona. Chequeo mínimo obligatorio antes de entregar cualquier candidato:
> 1. **Dominio raíz + página "About / Quiénes somos"** → ¿habla alguien en primera persona?
> 2. **Pie de página completo del sitio** → ahí aparece el back-end: *membership*, login de programas, podcast, comunidad, área de afiliados, coaching.
> 3. **Todas sus redes** (Instagram, Facebook, TikTok, YouTube, Pinterest) → ¿hay una persona a cámara?
> 4. **¿Existe escalera de valor?** membresía, mentoría, comunidad paga, evento en vivo.
>
> **Si el anuncio va DIRECTO al checkout o a una landing suelta, ir igual al dominio raíz.** Ese es el caso donde la marca personal se esconde, porque el embudo nunca te hace pasar por el sitio.
>
> **Caso real (caza profesiones, 5-nov-2026):** *Planning Playtime* 🇺🇸 se entregó como **candidata A** (38/57 sobrevivientes, creativos desde marzo, 8 meses de gasto). Tiene **nombre de producto**, así que pasó el chequeo superficial. Su propio About dice *"My name is Amy"* y el pie de página lista **Membership, Elite Reading Coach, Monthly Binders, podcast y área de afiliados**: el bundle de $24.97 es el tripwire de una escalera de valor completa. Estaba todo a un clic. **Lo detectó el usuario, no la caza.**
> ⚠️ **La otra cara: FALSA marca personal hecha con IA** (Carlos, 2026-11-21). **Antes de
> descartar por Filtro A, verificar a mano que la persona exista.** Muchos operadores
> inventan una persona con IA —nombre, cara, Instagram con contenido— para que la oferta
> parezca de un gurú: así cuesta más modelarla y queda afuera de los filtros de quien caza.
>
> **Caso real:** *Chef Mari* / «Maria Maciel» 🇧🇷 ([[receitas-para-congelar]], 27/32) firma
> la landing y tiene el Instagram `mariamacielvaladaogestao`. Era **una persona falsa
> generada con IA** → el Filtro A **pasa**. Lo detectó el usuario, no la caza.
>
> **Cómo se verifica (en Chrome, en sus redes):** persona real = historial largo y anterior
> al producto, seguidores y comentarios orgánicos, video hablando sin cortes, rastro fuera
> de su propio embudo (prensa, otros sitios). Falsa = cara de IA, cuenta nueva, contenido
> solo del producto. **Falsa marca → pasa A**, y además es señal de un operador que se
> esconde de los clonadores. **Si no se pudo verificar, A queda «por verificar», nunca
> «descartado».**

- **Lo que SÍ queremos**: páginas **fantasma / sin marca personal** (nombre genérico o de producto, sin gurú detrás), que **viven o mueren por la economía del front-end**. Ahí el volumen sostenido SÍ prueba que el infoproducto de entrada es rentable solo → eso es lo modelable.

### Filtro B — Entrar al EMBUDO con el navegador (obligatorio, comprar con los ojos) 🔎
**Nunca asumir el funnel por el anuncio.** Para cada candidato que pasó el volumen/longevidad, **abrir la página del anuncio en el navegador** y recorrer el embudo hasta el checkout. No listar nada sin haber hecho este paso.

**Procedimiento (rápido, ~1-2 min por candidato):**
1. Abrir el `ad_snapshot_url` (Browser MCP `navigate`, o Chrome MCP si hace falta la sesión logueada). Ahí se ve el creativo y el **link de destino** (botón/CTA del anuncio).
2. **Seguir ese link de destino** hasta la landing real y avanzar el funnel un paso más (scrollear la página, buscar el botón de compra, llegar al checkout).
3. Leer la página con `get_page_text` / `read_page` y **clasificar el tipo de embudo**:
   - **VSL** (video sales letter — video largo + botón de compra),
   - **TSL / advertorial→VSL** (texto largo que **sí** empuja a una oferta con checkout),
   - **quiz/survey → oferta**,
   - **directo a checkout / página de producto con precio**.
4. Confirmar que la página **está diseñada para vender un infoproducto**. Puede ser de dos formas:
   - **Checkout visible directo**: precio + botón de compra a la vista.
   - **VSL/TSL con oferta diferida**: NO hace falta que el botón aparezca ya. Alcanza con que la página esté **construida alrededor de un video con una promesa clara** (hook/promesa arriba, video reproduciéndose, subtítulos/copy que venden, headline del tipo "descubrí cómo…"). El botón de compra suele aparecer **con retraso, recién al minuto 10-15** del video — es un patrón normal de las VSL, no un motivo para descartar.

> ⚠️ **No descartar por "no veo botón".** En VSL/TSL el CTA aparece tarde a propósito. La pregunta correcta no es "¿hay botón ahora?" sino **"¿esta página está diseñada para venderme algo?"**: ¿hay un video con una promesa, una oferta insinuada, un producto prometido adelante? Si sí → PASA (anotar "VSL con botón diferido"). Confirmar el precio/checkout es ideal, pero su ausencia en los primeros minutos **no** lo invalida.

**Qué es PASA vs FALSO POSITIVO:**
- ⛔ **WhatsApp afuera, sin excepciones (Carlos, 2026-11-23):** si el clic va a `api.whatsapp.com` / `wa.me` o el anuncio es de «enviar mensaje», es **🚫 WhatsApp** aunque tenga 10+ con 7+ días. No hay ficha ni re-conteo. **LINE** (`line.me`, `lin.ee`) y **KakaoTalk** (`pf.kakao.com`) cuentan igual desde el 2026-12-01.
- ✅ **PASA**: el clic termina en una VSL/TSL/quiz/checkout **diseñada para vender un infoproducto** — hay promesa + video/oferta, aunque el botón esté diferido.
> 🚩 **Falso positivo nuevo: AD ARBITRAGE disfrazado de nicho.** Páginas que parecen estar en el nicho pero son **granjas de contenido monetizadas con display**: no venden, cobran por el clic. **Se detecta en un segundo mirando los títulos de creativo de la misma página**: si mezclan temas sin relación, es arbitraje.
>
> **Caso real (5-nov-2026):** *Carolyn Cook* 🇺🇸 apareció buscando tiroides con *«Thyroid-friendly breakfast ideas»*. Sus otros 23 anuncios activos: *«Used Tacoma 4x4 Guide»*, *«Guide to Snow Blowers on Clearance»*, *«Cloud Storage Uses»*, *«Understanding Bladder Tumor Surgery»*. Otra firma del patrón: CTA genéricos tipo *«Learn More»* y *«(Discover)»*, y varias páginas corriendo los **mismos títulos** pagando en una moneda que no corresponde al país (tres páginas sobre hígado graso anunciando en 🇺🇸 y pagando en **EUR**).
>
> **Y para la cosecha vale oro:** un ángulo ocupado **solo** por arbitraje de contenido está **libre como oferta** — hay tráfico y hay interés, pero nadie vende nada.

- ⛔ **FALSO POSITIVO típico**: el clic lleva a **una página de puro texto (advertorial/artículo) que NO empuja a ninguna oferta** — no hay video con promesa, no hay producto prometido, no hay CTA (ni diferido), es contenido que se agota en sí mismo. Si la página no está armada para vender nada, **no hay oferta que modelar → descartar** (por más ads que tenga). Igual de sospechoso: link roto, redirect a home genérica, o "solo junta leads/seguidores" sin ningún producto prometido.
- Anotar en el output: **tipo de embudo verificado** (VSL / TSL / quiz / directo), qué infoproducto vende y a qué precio. Si no se pudo verificar (link caído, requiere login, geobloqueo), decirlo explícito — no darlo por válido.

### Filtro C — ¿El front-end es el producto, o es carnada de un back-end? 
Aunque tenga BCL y venda algo, preguntarse **de dónde sale la plata**. Si el front-end barato es claramente la puerta a una escalera de valor cara (upsells agresivos a mentoría/coaching, marca detrás), el front-end **no está validado como producto rentable por sí solo**. Modelable = el infoproducto de entrada se sostiene solo.

> Regla de oro: **modelamos productos, no marcas.** Un winner válido es una oferta de front-end que un desconocido sin audiencia podría relanzar y que se banca sola. Si para funcionar necesita una marca personal o un back-end high-ticket que nosotros no tenemos, es un falso positivo.

### Filtro A-bis — ¿Es un MARKETPLACE DE EXPERTOS CONTRATADOS? → DESCARTAR

Variante del Filtro A que **no se detecta mirando la página de Facebook**, porque la
fanpage es fantasma y el tráfico es pago y frío. El negocio igual depende de un experto.

**Señales:**
- La página del producto dice **"Author:" / "Instructor:" / "Meet the course author"** con nombre propio y credenciales (*"más de 10 años de experiencia, ha ayudado a miles de…"*).
- El sitio recluta instructores: **"Become a coach" / "Become a Course Creator" / "Vacancies"**, o un subdominio de autores.
- El catálogo tiene **decenas o cientos de productos de autores distintos**.
- El post-pago incluye **"hacele preguntas al autor"**, comunidad o eventos en vivo.

**Por qué se descarta:** no es un gurú con audiencia (el Filtro A clásico pasa), pero para replicar la oferta hay que **conseguir y filmar a un experto con credenciales**, más montar un área de miembros con Q&A. Eso no es nuestra línea de producción.

> **Caso real (caza nichos masivos, 5-nov-2026):** *Newmindstart Body* 🇺🇸 se entregó como **candidata A**. Página fantasma, tráfico frío, Filtro A clásico limpio. Pero cada curso tiene autor con credenciales (*Alexey Kushnarenko*, "10+ años, ha ayudado a miles de hombres"), el sitio recluta coaches, el catálogo tiene **290+ cursos** y el back-end es una **membresía de $89** con comunidad y eventos. **Lo detectó el usuario, no la caza.**

### Filtro D — ¿Cuál es EL ENTREGABLE? → la pregunta que más candidatos mata ⛔

**Obligatorio y eliminatorio.** No alcanza con que venda un infoproducto: tiene que vender
un infoproducto **que nosotros podamos producir**.

**Dónde está el dato:** en la landing, en el bloque "Course includes" / "What you get" /
"Qué incluye", y en el FAQ (*"Is it printable or digital only?"*, *"¿Es producto físico?"*).
Buscar literalmente estas palabras en el texto de la página:

| Formato detectado | Veredicto |
|---|---|
| `PDF` · `instant PDF download` · `printable` · `print-ready pages` · `worksheets` · `fillable PDF` · `ebook` · `guía` · `plantilla` · `imprimible` · `planilla` · `planilha` · `spreadsheet` · `Google Sheets` | ✅ **MODELABLE** |
| `video lessons` · `video course` · `expert-led video` · `lecciones en video` | ⛔ no es nuestra producción |
| `members area` · `personal account` · `ask the author` · `community` · `live events` · `login` | ⛔ infraestructura que no tenemos |
| `paperback` · `hardcover` · `free shipping` · `tracking` · `estimated delivery` | ⛔ producto físico |
| `subscription` · `per month` · `trial` · `auto-renew` · `cancel anytime` | ⛔ suscripción |
| `audiobook` solo | ⛔ (si viene **con** PDF, mirar si el PDF es el núcleo o el bonus) |

> ⛔ **La regla que faltaba: el entregable se verifica contra NUESTRA capacidad de producción, no en abstracto.** Antes de entregar un candidato hay que **escribir en la ficha qué habría que producir para replicarlo**. Si la respuesta no es "un PDF/guía/plantilla", el candidato no pasa — por más fuerte que sea la evidencia de mercado.
>
> **Caso real (5-nov-2026):** la ficha de *Newmindstart Body* **ya decía** "14 lecciones de video" y aun así se entregó como candidata A. **El dato estaba; faltaba la consecuencia.** Su oferta de Kegel Yoga tenía 41/41 sobrevivientes y 76,9 días — la evidencia más fuerte de todas las cazas — y no sirve igual.
>
> **Otros dos del mismo día:** *Best Audiobook Store* 🇺🇸 (17/33, tandas de 32,8 d) y *The Amish Ways* 🇺🇸 (≥18/188) eran los dos **libros impresos** con bonos digitales, cobrando por CheckoutChamp y Digistore24. Y el **enjambre de savings binders** 🇺🇸 (125 anuncios en ~25 fanpages) eran binders físicos de dropshipping.

**Ojo con dos confusiones habituales:**
1. **El creativo es video pero el entregable es PDF.** Pasa siempre: los anuncios se filman y el producto se imprime. Mirar el entregable en la landing, no el formato del anuncio. *(Caso: The Ascent Club entrega "Instant PDF download, 300 print-ready pages" con creativos en video.)*
2. **"Video" como tema adentro del producto.** Un módulo llamado "cómo dar tu sesión por videollamada" dentro de un PDF no lo convierte en curso de video.
<!-- regla:planilla-es-plantilla -->
3. **Una planilla es plantilla: ✅ modelable (Carlos, 2026-12-26: «Corregí todo lo que necesitamos para mejorar»; PC y nube).** Una planilla de Excel o Google Sheets, o un «gerador», «sistema» o «automático» que arma un PDF o un informe a partir de lo que carga el comprador, se entrega igual que una plantilla. **Software ⛔ es solo** un programa que se instala, una app de tienda o una web con usuario y contraseña. «Gerador», «sistema», «automático» o «app» en el título del anuncio no alcanzan para descartar: se abre la landing y se busca `planilha` · `planilla` · `spreadsheet` · `Excel` · `Google Sheets` · `template`. *Caso: Reescrevendo seu Caminho 🇧🇷 (26-12), 5 planillas para terapeutas que la nube tiró como «software» y pasaban con 12 a 30 sobrevivientes.*
<!-- /regla:planilla-es-plantilla -->

### Chequeo fijo — ¿Escala a varios países? → si es local, DESCARTAR 🌍

**Regla de Carlos del 2026-12-02. Es eliminatoria, aunque pase la vara.** El método es testear → escalar →
**traducir**, así que la oferta tiene que poder venderse en otros mercados. Pregunta: *¿el producto se
traduce a otro mercado sin reescribir el contenido?*

- 🚫 **«local, no escala»:** el contenido depende de **la ley, los impuestos, los trámites, un examen o una
  certificación de un solo país**. Casos: *Mapa Fiscal 2027* 🇲🇽 (reforma fiscal, 13/32), *Guia
  Reforma Tributária* 🇧🇷 (17/26), *Guia do Imóvel Rural* 🇧🇷 (CCIR, ITR y CAR, 10/21), *Edital
  Ilustrado OAB* 🇧🇷 (14/55) y, el 23-nov, *416 mapas GCM Santana* 🇧🇷 (edital local).
- ✅ **Escala:** el tema existe en todos los mercados aunque cambien los detalles. Por ejemplo, herencia,
  anatomía, idiomas, oficios y pareja. Si una parte cita leyes de un país (*My Executor Kit* 🇦🇺),
  se anota para adaptarla al modelar. No es descarte.
- ✅ **Adaptado al país no es local (Carlos, 2026-12-03):** si el mismo formato se vende igual en otros mercados y solo cambia la parte legal (guías por cantón o estado, modelos de testamento del país), **clasifica**. Caso: Le Classeur Si Demain 🇨🇭 (Equilia, 183 / 224), el mismo molde que los kits de herencia y papeles de 🇬🇧 y 🇦🇺. Local es solo lo que no tiene equivalente afuera: un examen, una reforma o un trámite de un solo país.
- Lo que no escala es **el contenido, no el país**: ver [[ningun-pais-se-descarta]].
- Va a la cosecha (Paso 4) como cualquier descarte. El ángulo y el formato se rescatan aunque la oferta no
  sirva. Ejemplo: *«Cientos de páginas… o un mapa»*, rescatado de Mapa Fiscal.

### Chequeo fijo — ¿Es el original o un clon? (Carlos, 2026-12-12; PC y nube)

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

## Señales de winner — escalera de certeza

Cuanto más arriba, menos apuesta:
> Todos los niveles se cuentan sobre los **sobrevivientes** (ads con 7 o más días corriendo, en el país cazado), nunca sobre el total de activos.

- **Vigilancia**: 4-6 sobrevivientes. Re-conteo con fecha.
- **Cerca**: 7-9 sobrevivientes. Ni candidato ni descarte: re-conteo con fecha.
- **Pasa**: **10+ sobrevivientes** sobre una misma oferta, en el mismo país, en cualquier
  mercado. Es la vara: de acá para arriba se audita con el gate. No se piden tandas.
- **Nivel 3 — WHALE (la casi-segura)**: **100+ sobrevivientes** sobre una misma oferta y en el
  mismo país, y/o los mismos ads corriendo **45-90+ días** sin pausa.

> 🐋 **El umbral del whale es 100, decidido por Carlos el 2026-11-15.** Reemplaza al
> «50-100+», que no era un umbral sino un rango. **Se cuenta igual que todo lo demás: 100
> SOBREVIVIENTES —anuncios de 7+ días todavía activos— sobre UNA oferta y en UN país**, no
> 100 activos.
>
> ⛔ **Los 100 activos no cuentan.** Una página con **100 activos y 0 sobrevivientes no es un
> whale: es una fábrica de churn** (caso *Paquete de Diseños* 🇨🇴, ~104 activos y 0). Y 160
> activos repartidos en 20 verticales son Nivel 1, no whale (caso [[the-ascent-club]]).
>
> 📌 **Relación con el score:** la señal ② del score pide **50+**, o sea **la mitad del
> whale**. Un whale saca ② siempre; tener ② no te hace whale.

La señal más fuerte no es el tamaño sino el **escalonamiento**: tandas sucesivas a 10, 20, 40,
60 días prueban que el anunciante fue dejando vivo lo que ganaba, tanda tras tanda. Nadie
banca gasto perdedor 2-3 meses: la longevidad sostenida es la prueba de rentabilidad más dura
que da la Library. Al detectar un whale, ir a profundidad: enumerar todo su arsenal con
`page_ids`, mapear landings, precios y ángulos.

> ⚠️ **Un whale NO se salta el gate.** Pasa a auditoría como cualquier otro, y cae igual si
> falla un filtro. Casos medidos: *Nurse Well Versed* 🇺🇸 con **50 sobrevivientes y 163,9 días**
> cae por libro espiralado; *LifeTrove* 🇺🇸 con **170 anuncios y 175 días** cae por binder
> físico. **El volumen valida la oferta, no la hace modelable.**
- **Duplicación de creativos**: el mismo creativo repetido 10-20 veces = ese ya ganó el test interno del anunciante. Anotar esos `ad_snapshot_url` aparte — son los ángulos a modelar primero.
- Todos los creativos apuntando a la MISMA landing (si apuntan a landings distintas, todavía está testeando).
- Sin "follow me ads" (perfiles que solo juntan seguidores no venden).
- Misma oferta corriendo en 5-10 fanpages distintas = se esconde de los cloners → convierte seguro.
- **Descartar marcas personales consolidadas** (ver Paso 3, Filtro A): su front-end es carnada de un back-end high-ticket que nosotros no tenemos → NO modelable, por más volumen/longevidad que tenga.
- **Descartar todo lo que no pase la verificación de embudo** (Paso 3, Filtro B): si al entrar no vende un infoproducto (advertorial sin checkout, página muerta), es falso positivo aunque tenga meses corriendo.
- Descartar fanpages con "fronts" duplicados que no gastan.

## Paso 4 — COSECHA DE DESCARTES (obligatorio) 🌾

**Un candidato que no clasifica no se tira: se cosecha.** La mayoría del valor de una caza
está en los descartados, porque **ellos ya pagaron el test de mercado** que nosotros no
tenemos que pagar.

De **cada** anunciante descartado (por marca personal, marketplace de expertos, formato,
producto físico, suscripción, conteo por oferta — cualquier motivo), extraer y guardar:

| Qué se cosecha | Cómo se anota |
|---|---|
| **Ángulo / mecanismo** | La promesa y el mecanismo bautizado, citados textual en su idioma. Va a `wiki/angulos/` si es reutilizable |
| **Avatar** | A quién le habla, con la especificidad del copy (no "mujeres 45+" sino *"enfermera jefa de 56 en terapia intermedia que reza a las 6:45 en el cuarto de insumos"*) |
| **Hueco geográfico** | Países donde el término da **0 anuncios**, con la keyword exacta probada |
| **Hueco de formato** ⭐ | Si la demanda está probada pero **solo existe en video / suscripción / libro físico**, el formato PDF del mismo ángulo está libre. **Este es el hallazgo más valioso de un descarte** |
| **Ancla de precio** | Qué ticket soporta el nicho, por mercado y moneda |
| **Keywords que funcionaron** | Las que trajeron resultados y las que dieron cero, para no repetir el barrido |
| **Estructura de oferta** | Cantidad de volúmenes/bonos/bumps y el techo de AOV |
| **Pasarela por mercado** | Para saber si se puede replicar en [[checkout-impultienda]] |

**Dónde se guarda:** el banco de descartes del cerebro,
`wiki/estrategias/banco-de-descartes.md`, más los ángulos reutilizables en `wiki/angulos/`
y los huecos en la tabla de mercados de `wiki/cazas/cazas.md`.

> **El hueco de formato, explicado:** si un operador probó un ángulo con **41 anuncios y
> 77 días** y lo entrega en video, la demanda está validada **y nadie está sirviendo a la
> gente que quiere imprimirlo**. Eso vale más que un candidato modelable mediocre.
>
> **Caso real:** *Newmindstart Body* se descartó por video, y dejó el ángulo
> «bautizá el órgano culpable» (psoas, nervio vago, suelo pélvico), el avatar del hombre
> con disfunción pélvica que compra a tráfico frío, **🇩🇪 y 🇫🇷 con 0 anuncios**, y el hueco
> de formato: el protocolo de 21 días como **PDF ilustrado** no lo vende nadie.

**Regla de cierre de caza:** una caza sin candidatos modelables **no es una caza fallida**
si dejó ángulos, huecos y keywords documentados. Decirlo así en el output.

### ⛔ Un TESTER dentro de tu hueco no valida nada

**El error más fácil de cometer al cosechar.** Cuando identificás un hueco y encontrás a
alguien recién entrando en él, la tentación es presentarlo como hallazgo. **No lo es.**

> **Corrección del usuario (5-nov-2026):** *«No están validados con los parámetros de
> cantidad de anuncios y tiempo prendidos. Plan Hashimoto 21 tiene solo [un] anuncio que va
> hacia esa oferta. No está validada esa oferta.»*
>
> **Caso real:** se entregó *Planul Hashimoto 21* 🇷🇴 como hallazgo 🎯 — el único PDF del
> nicho de tiroides, 79 lei, Shopify. **Tenía 1 anuncio apuntando a la oferta, sobrevivientes =
> 0 y diez horas de vida.** No llegaba ni a Nivel 1 (que pide 8+ sobrevivientes). Estaba
> anotado como «tester, 0 sobrevivientes de 1» y aun así se encuadró como descubrimiento.

**El sesgo que lo causa:** la **novedad** arma un relato atractivo («nació hace 10 horas»,
«la ventana se está cerrando», «alguien está ejecutando justo lo que vimos») y *se siente*
como evidencia. No es evidencia. **La evidencia son los sobrevivientes y la longevidad.**

**Y encontrar un tester en tu hueco es neutro tirando a malo:** puede ganarte la carrera, y
vos seguís sin saber si la oferta funciona.

**Cómo se reporta un tester, obligatorio:**
1. Encabezarlo **«OFERTA NO VALIDADA»**, no con un 🎯.
2. Poner la tabla de umbrales al lado del dato real (pasa 10+ · cerca 7-9 · vigilancia 4-6, iguales en todos los mercados ·
   score ① 45 d · score ② 50+) para que el hueco entre lo pedido y lo que hay se vea.
3. Decir qué prueba exactamente: **que otra persona tuvo la misma idea.** Nada más.
4. Archivarlo como **señal de mercado**, no como candidato, y fijar **fecha de re-conteo**.

> **Y la distinción que hay que hacer siempre explícita: HUECO ≠ VALIDADO.** Que nadie
> ocupe un formato no prueba que ese formato venda. Entrar en un hueco sin oferta probada
> **no es modelar un winner: es ser el primero en testear.** Riesgo distinto, decisión
> distinta — y el dueño tiene que poder verlo escrito para decidir.

## Veredicto de competencia

Contar cuántos anunciantes distintos atacan la misma promesa:
- **ENTRAR** 🟢: 2-6 anunciantes activos con gasto sostenido y ninguno domina → demanda validada y espacio.
- **SUBNICHO** 🟠: 7+ anunciantes con creativos muy parecidos → validado pero **altamente competido**. **NO se descarta** (ver abajo). Proponer 3 subnichos concretos (mismo dolor, avatar más específico).
- **DESCARTAR** 🔴: 0-1 anunciantes o ads que mueren a los pocos días → demanda no validada. O falla el gate de 5 filtros.
- **WHALE DOMINANTE**: un jugador domina con señales de Nivel 3 → no competirle de frente en su mercado. Modelar su oferta y lanzarla traducida en otro mercado con hueco (ver abajo).

### 🟠 Nunca declarar un nicho "quemado"

⛔ **La palabra "quemado" está prohibida en el output de esta skill.** Un nicho muy
competido **no se descarta**: se clasifica 🟠 **evaluable** y se decide en la capa de
**ángulo y avatar**.

> **Corrección del usuario, 2026-11-05:** *«No lo considero quemado al 100 % pero sí
> altamente competido y demasiadas ofertas similares por su facilidad y menor necesidad de
> creatividad. Antes de descartar habría que revisar bien los ángulos y avatares. Hay
> muchos que han podido escalar, por lo tanto los clasificaría como amarillo 🟡 y
> evaluable.»*

**El razonamiento:** la saturación es más alta justamente donde el **formato es fácil de
producir** —imprimibles, plantillas, guías— y eso es señal de **demanda**, no de
techo. Ahí ya escaló mucha gente. **Lo que se agota es el ángulo, no el nicho.** Declararlo
quemado tira la demanda probada junto con el ángulo gastado.

**Procedimiento obligatorio ante un 🟠 — el mapa de ángulos y avatares.**
Antes de bajar un nicho competido, armar esta tabla con los jugadores activos:

| Anunciante | Sobrevivientes | Mecanismo / ángulo | A quién le habla | Precio |
|---|---|---|---|---|

Y después responder las tres preguntas:
1. **¿Queda un ángulo sin usar?** (todos atacan el mismo mecanismo → hay hueco de ángulo)
2. **¿Queda un avatar sin atender?** (todos le hablan al mismo → hay hueco de avatar)
3. **¿Queda un formato sin servir?** (ver Filtro D y el hueco de formato del Paso 4)

**Solo si los tres están cubiertos se baja a 🔴.** Si queda uno libre, el nicho es entrable
con ese hueco como diferencial, y así se entrega.

> En un 🟠 el diferencial **no puede ser el producto** (es fácil de copiar, por eso está
> saturado): tiene que ser el **ángulo**, el **avatar** o el **mercado**.

## (Opcional) Arbitraje multi-mercado

Si encontrás un winner fuerte, chequeá si el mismo ángulo está libre en otro mercado. Repetir la búsqueda con `countries: ["<ISO-2>"]` traduciendo el término:
- 🇧🇷 Brasil (`["BR"]`) — **la cuna de las olas low-ticket → solo FUENTE, no destino (Paso 1).** Lo que se ve
  acá llega a los demás después
- 🇨🇴 🇲🇽 🇪🇸 🇨🇱 🇵🇪 — el bloque hispano
- 🇺🇸 🇬🇧 🇨🇦 🇦🇺 — el bloque inglés
- 🇮🇹 🇫🇷 🇩🇪 🇵🇹 🇦🇹 🇨🇭 🇳🇱 🇧🇪 — Europa occidental
- 🇷🇴 🇵🇱 🇨🇿 🇭🇺 — el Este
- 🇯🇵 🇹🇼 🇰🇷 — Asia (sumada el 2026-12-01)

**Los 25 son destino y fuente** (igual que en las rutinas de la nube): se vende en cualquiera de
ellos. Asia todavía no tiene lugar en el orden de prioridad: lo fija Carlos. **Orden de prioridad de destino:** 1) inglés (US/GB/CA/AU), 2) Europa occidental, 3) el
Este, 4) Latam (BR y el bloque hispano). Latam va último por **ticket**, no por demanda: R$ 9,90-37
en 🇧🇷 contra los US$ 30-109 de 🇺🇸🇪🇺. El ticket se anota siempre en moneda local.

Se **modela** desde el mercado fuente (saturado, funnels maduros) y se **lanza** en un destino
con 0-3 players débiles. Si en el destino ya aparecen testers con ads de pocos días, la ventana
se está cerrando.

## Re-conteo en la PC de lo que trae la nube (Opus, a pedido) 🔁

Desde el 2026-11-22 (pedido de Carlos, para ahorrar tiempo y tokens). **Solo se re-cuenta lo que
la nube no puede cerrar**: la lista «🔎 Para re-contar en la PC» y las tarjetas nuevas de
`cazas/bandeja.md` del repo `benexxus/cazas-nube`. No se re-cuenta el día entero.

**Qué herramienta manda** (CEREBRO de la nube §2.9, aprendido el 22-nov):
- **Página × país con menos de 50 activos → la API** (`ads_library_search` con `page_ids` +
  `countries` + `ACTIVE`), anuncio por anuncio con `ad_creation_time`. Es el número exacto.
- **50 o más, sospecha de apagados (⚠️ posible relanzamiento) o falta la landing → la Library web
  en Chrome con los dos scripts de `scripts/`.** La API devuelve como activos anuncios que la web
  ya muestra apagados (Paul Miller 🇨🇿: 14 «sobrevivientes», 0 reales); la web agrupa versiones
  bajo la fecha del anuncio más viejo y contarlas así infla (Céline Moreau 🇫🇷: 10 en la web, 5 por
  API). El script cuenta **cada tarjeta una vez (piso)** y da las versiones solo como techo.

**Para muchas páginas de una vez: [scripts/reconteo-navegador.py](scripts/reconteo-navegador.py)** (desde el 2026-12-20). Corre solo, con
Chrome sin ventana y sin sesión, 2 pestañas como máximo; retoma lo que falta y devuelve sobrevivientes / activos, tandas, +Duplicado y
+Antiguo por landing. También cuenta frases exactas. Uso y cómo leer «fin», en el encabezado. Control del 20-12: 107 / 107 y 74 / 74 iguales.
**Con `~` en vez de `|` barre por fecha** (ver «Barrido por plataforma» en el Paso 1).
**Límite:** con 900+ anuncios tarda 10-20 min y puede quedar parcial (`CORTADO` o `tiempo`): no usar ese número como total.

**Cómo: [scripts/reconteo-auto.js](scripts/reconteo-auto.js), una vuelta por página × país** (desde el
2026-11-23; reemplaza `reconteo-scroll.js` + `reconteo-extraer.js`, que quedan solo de respaldo). El
scroll y la extracción corren solos dentro de la página, así que el modelo no repite llamadas.
- **Por qué cambió:** la Library carga a tirones, con pausas de 7 s o más. El script viejo cortaba
  con ~5 s sin tarjetas nuevas: en Mente Académica 🇨🇴 se frenaba en 29 de 340 tarjetas y contaba
  de menos sin avisar. El nuevo corta con **15 s sin tarjetas nuevas o al llegar al total**. Además, el
  informe Opus del 23-nov gastó ~16 turnos repitiendo el paso de scroll; ahora es 1 (2 si es muy grande).
0. **Instalar, una vez por sesión:** `javascript_tool` en una pestaña de facebook.com con el archivo
   tal cual (Read una sola vez). Responde «instalado»: queda guardado en la pestaña.
1. **Un `browser_batch` por página × país** (se pueden encadenar 2-3 páginas en el mismo batch):
   - `navigate` a `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<XX>&view_all_page_id=<page_id>&search_type=page&media_type=all`;
   - `javascript_tool`: `new Function('return (' + (localStorage.rc_auto || window.name) + ')()')()` → «lanzado»;
   - `computer` `wait` 10, **1 por cada 30 anuncios + 2** (30 anuncios → 3; 340 → 12);
   - `javascript_tool`: `window.__rc || 'cargando · tarjetas ' + (document.body.innerText.match(/Identificador de la biblioteca|Library ID/g) || []).length`.
2. Si dice «cargando», otro batch solo con 3 `wait` + la lectura. Si dice «undefined is not a
   function», se perdió el guardado: reinstalar (paso 0) y repetir.
3. Devuelve una línea por landing: `sobrevivientes / activas`, el techo con versiones, las
   **apagadas**, cuántas fechas y la más vieja, y el arranque del copy (mismas reglas que el
   script viejo; lee la interfaz en español o en inglés). El corte de 7 días lo calcula con la fecha del día.
   Leer los scripts del disco con Read **una vez por sesión**, no reescribirlos.

**Antes de cerrar el conteo (2026-12-05):** agrupar por dominio y título; en las páginas con **10+
anuncios en total** en el país, abrir la landing de cada grupo para confirmar que es un solo producto, y
recién ahí contar. Esa visita es la misma del paso siguiente: **una sola por landing**.

**La lectura de la landing:** la de cada oferta que pasa se abre con Firecrawl **en dos partes**
(probado el 2026-11-29: la lectura `query` sola no trae el pie de página, que es donde aparece la
marca personal):
1. `formats: ["query"]`, `mode: "directQuote"` → qué recibe el comprador, precios, checkout,
   formato del entregable, WhatsApp y upsells (Filtros B y D).
2. `formats: ["markdown", "links"]`, `includeTags: ["header", "nav", "footer"]`,
   `onlyMainContent: false` → About, redes, membership, coaching (Filtros A y C).

Juntas pesan ~6 k caracteres contra ~17 k de la página entera. Si una parte vuelve sin el dato, se
trae la página entera; nunca se descarta por un dato que no vino. El veredicto va a la tarjeta de la
bandeja con una línea «Re-conteo PC <fecha>». Lo que la nube contó bien no se toca.

## Scripts de tablero y mantenimiento (2026-12-03, auditoría de proceso) 🧰

Salen de la auto-auditoría del 03-12: lo que antes se hacía a mano en cada pedido, ahora es un comando
que da siempre el mismo resultado. Python real: `C:\Users\Carlos\AppData\Local\Programs\Python\Python312\python.exe -I`
(nunca `python` del PATH). Los `.js` se pegan tal cual en `javascript_tool`.

| Script | Para qué | Uso |
|---|---|---|
| [scripts/ganadoras.py](scripts/ganadoras.py) | la lista única de keywords, igual en PC y nube: qué buscar hoy, si una ya se probó, cerrar la corrida y dejar las dos copias iguales | `lista <ZONA>` · `dup` · `cerrar` · `unir <carpeta> <carpeta>` (2026-12-25) |
| [scripts/tablero.py](scripts/tablero.py) | ranking de «Candidatos vivos» (score ↓ · sobrevivientes ↓ · días ↓ · ticket ↓, con cambio fijo fechado) y chequeo tabla ↔ ficha ↔ índice | `tablero.py ranking --min-usd 13 --top 20` · `tablero.py chequear` |
| [scripts/simbolos.py](scripts/simbolos.py) | cambiar un símbolo de la [[leyenda]] en todo lo vivo (nunca RAW/ ni log.md), pares a la vez para intercambios, con contexto y texto protegido | sin `--aplicar` simula; ver la ayuda del archivo |
| [scripts/nube-sync.sh](scripts/nube-sync.sh) | clon/pull de `benexxus/cazas-nube` → comando → skill PC → repo → commit → push → verifica `origin/main` | `SCRATCH=<scratchpad> bash nube-sync.sh "<mensaje>" <comando>` |
| [scripts/extraer-landing.js](scripts/extraer-landing.js) | precios, páginas, bumps, marca, testimonios en chat y salida a WhatsApp / LINE / Kakao de una landing en ~400 tokens | si `precios` sale vacío, recién ahí leer la página entera |
| [scripts/lint_vocabulario.py](scripts/lint_vocabulario.py) | términos retirados de la sección Vocabulario de la [[leyenda]] en todo lo vivo (nunca RAW/ ni log.md) + índice de memoria ↔ archivos; no cambia nada | `lint_vocabulario.py <memoria> Cerebro/wiki .claude/skills` después de cada cambio de vocabulario (2026-12-05) |
| [scripts/historial_termino.py](scripts/historial_termino.py) | cuándo y por qué apareció o cambió un término: una línea por entrada del log que lo menciona | `historial_termino.py Cerebro/log.md "oferta × país" tandas` (2026-12-05) |
| [scripts/original_vs_clon.py](scripts/original_vs_clon.py) | veredicto original / clon con la regla del 12-12: fechas, sobrevivientes y desempate siempre iguales | `original_vs_clon.py <json...> --candidato <page_id> --pais XX --hoy AAAA-MM-DD --mismo id,id` (2026-12-12) |
| [scripts/bloques.py](scripts/bloques.py) | una regla, una fuente: copia los bloques `<!-- regla:… -->` de la skill a la wiki y a `CEREBRO.md`; `--check` avisa desvíos | `bloques.py scripts/reglas.json --check` · `--aplicar [--nube <clon>]` después de cada cambio de regla (2026-12-12) |

- **La leyenda única** de símbolos vive en `Cerebro/wiki/estrategias/leyenda.md`; un cambio de símbolo
  empieza ahí.
- `tablero.py ranking` **no reemplaza el criterio**: ordena lo guardado. Las notas «① hoy» / «② hoy»
  avisan que el último conteo ya cumple una señal que el score guardado no tiene: re-puntuar a pedido.
- `extraer-landing.js` muestra el precio que la página le da a **esta** conexión (Impultienda
  localiza: la landing de Pilates JP mostró US$ 24 desde acá y ¥3.980 en el checkout `?country=JP`). El
  precio del mercado se toma del checkout con `?country=<XX>`.

## Output

Devolver en el chat la **shortlist rankeada de 3-5 anunciantes** que pasaron TODOS los filtros (sobrevivientes suficiente **en el país cazado**, **+ Paso 3: no es marca personal, embudo verificado que vende un infoproducto**), cada uno con:
- **Nombre de la página + link a su perfil de Ads Library filtrado por el país donde anuncia** (obligatorio, ver abajo) + link a la landing
- **`sobrevivientes / total activos`** en ese país, y el escalonamiento de los sobrevivientes (ej: "≥40 / 64 — tandas de 10·16·29·54·65 d"). **Nunca el total solo.** Este par tiene que poder reproducirse abriendo el link que entregás: si no coincide, contaste mal.
- **Tipo de página**: fantasma/sin marca (✅ modelable) vs marca personal (⛔ descartar)
- **Embudo verificado**: a qué lleva el clic (advertorial→VSL→checkout / quiz / directo) + qué infoproducto vende y a qué precio. Si no vende nada verificable → no entra a la shortlist.
- **ENTREGABLE + qué habría que producir** (campo obligatorio, Filtro D): citar textual el bloque "Course includes / What you get" y escribir en una línea qué tendríamos que fabricar. Ej: *«PDF de 57 páginas → producible con [[ebook-apimart]]»* vs *«13 lecciones de video + área de miembros → NO producible»*.
- Hook/ángulo principal (el dolor que atacan = lo validado)
- Los `ad_snapshot_url` de los creativos más duplicados (esos son los ángulos a modelar primero)

**Y una segunda sección en el output: 🌾 Cosecha de descartes.** Por cada anunciante que no clasificó, una línea con: motivo del descarte · ángulo/mecanismo citado · avatar · hueco geográfico (keyword exacta + países en cero) · **hueco de formato** si la demanda está probada solo en video/suscripción/físico · ancla de precio. Una caza sin candidatos modelables **no es fallida** si deja esto documentado.

### 🔗 Link de Ads Library por anunciante — OBLIGATORIO

**Nunca presentar un anunciante sin el link a su perfil de Ads Library, y ese link SIEMPRE va filtrado por el país específico donde está anunciando.** Un link sin filtro de país mezcla mercados y hace inútil la lectura del arsenal.

Formato exacto (reemplazar `<PAIS>` por el ISO-2 y `<PAGE_ID>` por el id de la página):

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<PAIS>&view_all_page_id=<PAGE_ID>&search_type=page&media_type=all
```

Reglas:
- **Un link por anunciante, mínimo.** Si el anunciante corre la misma oferta en varias fanpages (patrón de esconderse de cloners), dar el link de **cada fanpage**, todas filtradas por país.
- Si corre en varios países, dar un link por país relevante en vez de uno global.
- `active_status=active` por defecto (es una caza de lo que está vivo). Cambiar a `all` solo si se está investigando el historial de una oferta.
- Este link es distinto del `ad_snapshot_url`: el snapshot muestra **un creativo**, este muestra **todo el arsenal de la página**. Se entregan los dos, no uno u otro.

⚠️ **Antes de presentar la shortlist, correr Paso 3 sobre cada candidato.** No listar nada sin haber (a) confirmado que no es marca personal consolidada y (b) entrado al embudo a verificar que vende un producto modelable. Es preferible una shortlist de 1-2 winners reales que 5 falsos positivos.

Cerrar con el veredicto (ENTRAR / SUBNICHO / DESCARTAR / WHALE) y, si aplica, el par mercado fuente→destino. Si el usuario quiere, guardar todo en un `01-caza.md`.

**GATE previo (Paso 3) — eliminatorio, no puntúa.** Para siquiera entrar al scoring, el candidato tiene que pasar los **cinco**:

| | Filtro | Pregunta | Se cierra mirando |
|---|---|---|---|
| **A** | Marca personal | ¿Hay un gurú con audiencia detrás? | Dominio raíz + About + **pie de página completo** + todas las redes |
| **A-bis** | Marketplace de expertos | ¿La oferta necesita un experto con credenciales a cámara? | "Author:" en la página del producto · "Become a coach" · tamaño del catálogo |
| **B** | Embudo | ¿La página está diseñada para vender un infoproducto? | Recorrer el funnel con el navegador hasta el precio |
| **C** | Back-end | ¿El front-end se sostiene solo o es carnada? | Upsells, membresía, escalera visible |
| **D** | **Entregable** | **¿Qué tendríamos que producir para replicarlo?** | Bloque "Course includes / What you get" + FAQ |

Además van los dos chequeos fijos, también eliminatorios: **WhatsApp afuera** (venta por WhatsApp, LINE,
KakaoTalk o mensaje directo) y **local, no escala** (ley, impuestos, trámites o examen de un solo país,
Carlos 2026-12-02). Y uno que no elimina, solo decide a quién se modela: **original o clon** (Carlos,
2026-12-12; ver «Chequeo fijo — ¿Es el original o un clon?»).

Si falla uno, queda afuera **por más score que sacaría**. Un whale de 1.000 ads con marca personal, un advertorial que no vende nada, o una oferta de 41/41 sobrevivientes y 77 días que entrega **video**, NO son candidatos.

**Y lo que falla el gate se cosecha (Paso 4), no se tira.** Todo descarte deja ángulo, avatar, hueco geográfico, hueco de formato, ancla de precio y keywords probadas.

**Score de 4 señales** (solo para los que pasan el gate; 1 punto c/u): ① longevidad — los sobrevivientes llegan a 45+ días; ② volumen — 50+ ads **entre los sobrevivientes** de un solo jugador sobre la misma oferta, en el país cazado; ③ duplicación — mismo creativo repetido 10+ veces **entre los sobrevivientes** (repetirlo en el churn de hoy no cuenta); ④ hueco de arbitraje — sin equivalente fuerte en un mercado destino prioritario. **4/4 = candidata A** (examen aprobado, copiala); 3 = candidata B; ≤2 = observar, no entrar todavía.

Recordatorio: el whale valida la **OFERTA**, no te salva de un test sucio. Landing degradada, pixel ciego o un solo conjunto queman igual — cuando lances, armá el test en serio.

## En la nube (modo bandeja) ☁️

Esta misma skill la leen las cinco rutinas de `benexxus/cazas-nube`. Ahí:
- **En lo técnico manda `cazas/nube/NUBE.md`** (git, sin navegador, embudo de dos etapas, Firecrawl
  en vez del navegador para la landing y la marca personal, horarios). **En criterio manda
  `cazas/nube/CEREBRO.md`**, que es la copia de esta skill y del cerebro.
- La salida no es el chat sino la **tarjeta en `cazas/bandeja.md`**, con el formato de
  `referencias/modos-y-bandeja.md` §5. **Una tarjeta por cada página que pasa**, sin tope.
- Lo que la nube no puede cerrar (tope de 50 que no baja, posible relanzamiento, landing que no
  abrió) va a «🔎 Para re-contar en la PC» y se cierra acá con el re-conteo de arriba.
- Una rutina **nunca** da veredicto DESCARTAR, escribe 🔴 en `descartados.md`, crea fichas de
  producto ni contacta vendedores: eso lo decide Carlos.
- **Cada corrida:** 20 keywords en los 5 motores, en **2 subagentes Sonnet** de 10 (antes eran 40
  keywords en 4 Haiku, que fallaban y se repetían). Snapshots y landings con lectura dirigida
  (`NUBE.md` §4).
- **Tablero semanal de motores:** en el primer «procesá la bandeja» de cada semana se arma, desde
  `cazas/semillas-usadas.md`, la tabla «motor · keywords · páginas con 10+ · pasa · tasa» de los
  últimos 7 días, junto con lo que costaron las corridas. **Carlos decide** si cambia el reparto
  3 · 2 · 1 · 2 · 12. Si en la semana no apareció ningún 🆕 molde nuevo, el tablero lleva una
  **alarma de encierro**.
