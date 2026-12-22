# Semillas — de dónde salen los nichos que todavía no miramos

Generador de nichos nuevos para las rutinas (pedido de Carlos, 2026-11-21). La cola se estaba quedando
sin nodos `virgen` porque el modo A repetía siempre las mismas 13-14 huellas. Este archivo es el
combustible: **las rutinas lo leen, no lo editan** (vive en `cazas/nube/`). Lo que van usando se anota
en `cazas/semillas-usadas.md`, para no repetir.

## 0. Cómo se usa (cada corrida, en la Etapa 1 de `NUBE.md` §7)

1. **Una keyword no se repite antes de 15 días, las nunca usadas van primero y las que dieron cero no vuelven**
   (orden de Carlos, 2026-12-22; reemplaza los 7 días del 2026-11-21: buscar productos y nichos que no tocamos, sin repetir keywords muy seguido). Antes de
   elegir cada semilla, fijate cuándo se usó por última vez, en cualquier sesión, también antes de este
   archivo: `grep -rin -- "<keyword>" cazas/cola.md cazas/semillas-usadas.md RAW/cazas-auto/`. La fecha
   sale de la fila (cola y semillas-usadas) o del nombre del archivo (`RAW/cazas-auto/YYYY-MM-DD-...`);
   vale la más reciente. **Para las huellas de §1, `python3 cazas/nube/indice-cazas.py semillas <Idioma>` hace
   este mismo cruce de una vez** y las devuelve ordenadas (las fechas futuras de la cola, que son agenda, no cuentan).
   - **No aparece** → nunca se usó: es la mejor semilla.
   - **Alguna vez dio «cero activo»** → no vuelve.
   - **Última vez trajo anuncios pero ninguna página con 10+ activos** → se revisa de nuevo a los 3 días (Carlos, 2026-12-22).
   - **Última vez con alguna página de 10+, hace 15+ días** → se puede volver a usar, pero solo cuando no quedan nunca usadas de
     ese tipo. Al repetirla, mirá sobre todo las páginas que no salieron la vez anterior.
   - **Todavía no cumplió su plazo (3 o 15 días)** → saltala.
2. Desde el 2026-11-29 este archivo alimenta sobre todo el **motor 5, exploración: 12 keywords por corrida** (60 por día entre las 5 sesiones; reparto 4 huellas · 4 molde × tema · 4 momentos, fuera de los moldes que ya ganaron) (`NUBE.md` §7, Etapa 1), más los temas que usan los motores 2 (tema vecino, §3-4) y 1 (espejo). Si un motor no tiene materia prima, sus keywords salen de acá. Las 12 de exploración se eligen así, en el idioma nativo de tu mercado (lo de abajo era el reparto de las 20 semillas de antes; hoy se aplica en proporción):
   - **Si tu idioma tiene lista en §5 (fábrica de keywords): 6 de §5** marcadas «exploración», nunca usadas
     primero · **2 huellas** de §1 · **2 molde × tema** (§2 × §3) · **2 momentos** (§4).
   - **Si tu idioma no tiene lista en §5: 4 huellas · 4 molde × tema · 4 momentos.**
   - En todos los casos, primero las nunca usadas, después las que cumplieron su plazo, la más vieja primero. Un tema que
     ya es nodo en `cazas/cola.md` o que cae en un molde que ya ganó no cuenta: saltalo.
   - **Las de §5 marcadas «vecino»** (exámenes y concursos con fecha) son materia prima del **motor 2**: van
     antes que los temas de §3.
   - En las sesiones de varios idiomas (EU: IT, FR, DE, PT, NL; ESTE: RO, PL, CZ, HU), repartí las 12 parejo
     entre los idiomas.
   - Si ya no quedan huellas nunca usadas de tu idioma, anotá «huellas nuevas agotadas en <idioma>» en
     `cazas/nube/log-nube.md` (una sola vez), para que Carlos pida sumar más.
3. Cada semilla se busca como **par de palabras nativas** (el buscador hace AND por palabra). Una
   combinación molde × tema se arma nativa, nunca traducida palabra por palabra del inglés.
   - Una combinación es **molde + tema y nada más**: `visa checklist`, `chess openings`, `tattoo aftercare`.
     Nunca `visa checklist pdf`. Las palabras de formato (`pdf`, `guide`, `download`, `template`) van solo
     si son parte del molde, como en `<tema> mind maps` o `<tema> in pictures`. (La prueba del 2026-11-21
     les agregó «pdf» y varias dieron 0 o 1 resultado.)
4. **Regla de alta.** Una página con **10+ anuncios activos** en una semilla, cuyo tema **no** está en
   `cazas/cola.md`, ni en `cazas/descartados.md`, ni en los nichos excluidos, entra a la cola como nodo
   `virgen` con la nota «apareció por semilla «<semilla>» el <fecha> (<sesión>)». La próxima corrida de tu sesión lo perfora
   dentro de sus 20 keywords propias (`NUBE.md` §5).
5. **Catálogo de operadores.** Cuando un operador de la tabla «Operadores a seguir» lanza un producto
   de un tema que no está en la cola, ese tema entra igual, como `virgen` con «apareció en el catálogo
   de <operador>».
6. Al cerrar, una línea por semilla en `cazas/semillas-usadas.md` (Edit al final, nunca Write).

> Nichos excluidos, siempre: neurokids, recetarios, actividades-para-adulto-mayor,
> manualidades (religioso salió el 2026-11-29). Si una semilla los trae, se ignoran sin anotarlos.
> 🟣 **Salvo en ASIA** (Carlos, 2026-12-03): en 🇯🇵 🇹🇼 🇰🇷 se cazan y tienen su «Tanda 🟣» en §5.

## 1. Huellas de formato, por idioma

Pares de palabras que delatan un infoproducto sin decir de qué tema es. El tema aparece en los resultados.

**Inglés (EN: US, GB, CA, AU)**
`instant download` · `printable pdf` · `digital download` · `workbook pdf` · `cheat sheet` ·
`study guide` · `printable flashcards` · `mind maps` · `checklist pdf` · `template bundle` ·
`spreadsheet template` · `notion template` · `canva templates` · `step-by-step guide` ·
`quick reference` · `illustrated guide` · `visual guide` · `explained visually` · `in pictures` ·
`on one page` · `lifetime access` · `instant access` · `emailed instantly` · `gumroad` · `payhip` ·
`stan store` · `systeme io` · `etsy digital` · `mini course` · `video course` · `starter kit` ·
`toolkit pdf` · `30-day plan` · `printable planner` · `printable journal` · `only $7` · `only $9` ·
`just $17` · `$27 today` · `£9 today` · `£17 only`
↳ sumadas el 2026-11-23 (pedido de Carlos; revisadas por revisor-traducciones, que sacó 26 por genéricas): `no physical product` ·
`printable checklists` · `ready-to-use templates` · `fill-in-the-blank` · `downloadable guide` · `swipe file` · `printable guide` ·
`field guide` · `pocket guide` · `PDF handbook` · `quick start guide` · `beginner's guide` · `word-for-word scripts` ·
`copy and paste scripts` · `plug-and-play templates` · `SOP templates` · `printable charts` · `printable guided journal` · `study pack` ·
`practice tests` · `exam cram` · `pass on the first try` · `pass first time` · `revision pack` · `only $12` · `just $19` · `only $37` ·
`£12 today` · `$19 AUD` · `$19 CAD`
↳ en GB y AU van «pass first time» y «revision pack»; en US y CA, «pass on the first try».

**Español (ES: CO, MX, ES, CL, PE)**
`descarga inmediata` · `acceso inmediato` · `pdf descargable` · `guía pdf` · `guía práctica` ·
`plantillas editables` · `plantilla excel` · `cuaderno de trabajo` · `fichas imprimibles` ·
`mapas mentales` · `resumen visual` · `láminas ilustradas` · `checklist pdf` · `paso a paso` ·
`curso grabado` · `minicurso` · `acceso de por vida` · `te llega al correo` · `por WhatsApp` ·
`hotmart` · `kit digital` · `pack de plantillas` · `guía ilustrada` · `en imágenes` ·
`explicado fácil` · `en una página` · `solo hoy` · `$199 MXN` · `$19.900` · `$9.990` · `S/ 29.90` · `S/ 39` · `9,90 €` · `17 €`
↳ sumadas el 2026-11-23 (pedido de Carlos; las ES y EN se habían agotado): `garantía de 7 días` · `bonos incluidos` · 
`producto digital` · `formato digital` · `imprime en casa` · `recibes al instante` · `llega a tu email` ·
`pack de ebooks` · `biblioteca digital` · `100 plantillas` · `plantillas listas` · `formatos editables` ·
`formatos en word` · `plantillas canva` · `cuadernillo imprimible` · `manual ilustrado` · `guía definitiva` · `guía rápida` ·
`apuntes pdf` · `esquemas visuales` · `banco de preguntas` · `simulacro de examen` · `guiones listos` · `pago único` ·
`$97 MXN` · `$149 MXN` · `$14.900` · `$24.900` · `S/ 19.90` · `$4.990` · `7,90 €` · `12 €` · `US$ 9,99` · `USD 7`

**Portugués de Brasil (BR) — y de Portugal (EU/PT, con precios en €)**
`acesso imediato` · `pdf completo` · `apostila pdf` · `guia prático` · `planilha pronta` ·
`mapas mentais` · `resumo visual` · `e-book completo` · `material digital` · `kit digital` ·
`passo a passo` · `curso gravado` · `minicurso` · `acesso vitalício` · `receba no e-mail` · `kiwify` ·
`hotmart` · `pay hotmart` · `fichas para imprimir` · `checklist completo` · `modelo pronto` ·
`templates canva` · `manual ilustrado` · `guia ilustrado` · `numa página` · `R$ 19,90` · `R$ 27` ·
`R$ 37` · `R$ 47` · `por apenas` · `9,90 €`
↳ sumadas el 2026-11-30 (pedido de Carlos; salieron de la lista de la extensión EXTJUANF, cruzadas contra lo ya usado y revisadas por revisor-traducciones): `pdf ilustrado` · `material em pdf` · `planner digital` · `atlas em pdf` · `flashcards ilustrados` · 🇵🇹 `fichas ilustradas`

**Italiano (EU: IT, CH)**
`download immediato` · `pdf scaricabile` · `guida pratica` · `mappe concettuali` ·
`schemi riassuntivi` · `eserciziario pdf` · `modelli pronti` · `foglio excel` · `accesso immediato` ·
`accesso a vita` · `corso registrato` · `manuale illustrato` · `checklist pdf` · `kit digitale` ·
`quiz commentati` · `in una pagina` · `ricevi via email` · `solo 9,90` · `19 €`

**Francés (EU: FR, BE, CH)**
`téléchargement immédiat` · `pdf à télécharger` · `guide pratique` · `fiches de révision` ·
`cartes mentales` · `modèles prêts` · `tableau excel` · `accès immédiat` · `accès à vie` ·
`formation vidéo` · `guide illustré` · `checklist pdf` · `kit numérique` · `cahier d'exercices` ·
`en images` · `en une page` · `reçu par email` · `seulement 17 €`

**Alemán (EU: DE, AT, CH)**
`sofort download` · `pdf download` · `praxis leitfaden` · `lernkarten pdf` · `mindmaps pdf` ·
`vorlagen paket` · `excel vorlage` · `sofortiger zugriff` · `lebenslanger zugriff` · `videokurs` ·
`schritt für schritt` · `checkliste pdf` · `arbeitsbuch pdf` · `zusammenfassung pdf` ·
`ratgeber pdf` · `digitales paket` · `auf einer seite` · `nur 19 €`

**Neerlandés (EU: NL, BE)** — sumadas el 2026-11-21 y revisadas por revisor-traducciones
`direct downloaden` · `pdf downloaden` · `e-book pdf` · `ebook pdf` · `downloadbare pdf` · `digitale download` ·
`praktische gids` · `complete gids` · `visuele gids` · `stappenplan pdf` · `stap-voor-stapgids` ·
`printbare werkbladen` · `werkbladen pdf` · `mindmaps` · `kant-en-klare sjablonen` · `kant-en-klare templates` ·
`excel template` · `direct toegang` · `meteen toegang` · `onmiddellijk toegang` · `levenslange toegang` ·
`videocursus` · `in je eigen tempo` · `opgenomen lessen` · `minicursus` · `mini-cursus` · `checklist pdf` ·
`digitaal product` · `geen fysiek product` · `printbare planner` · `printables` · `canva templates` ·
`werkboek pdf` · `samenvatting pdf` · `oefenvragen pdf` · `direct in je mailbox` · `direct in je inbox` ·
`slechts €9` · `voor maar €19` · `slechts 9 euro` · `tijdelijke introductieprijs` · `e-book handleiding` ·
`op één pagina` · `op 1 pagina` · `in pdf-formaat` · `direct na betaling` · `direct na aankoop` ·
`eenmalige betaling` · `i.p.v.` · `nu voor`

> En Flandes se usa más `meteen` u `onmiddellijk` que `direct`. Sin comprobar cómo parte el buscador los
> guiones, el `€` y las tildes: si una huella da cero, probá la variante sin guion o sin tilde y anotalo en
> `cazas/nube/log-nube.md`.

**Rumano (ESTE: RO)** — revisadas por el agente revisor-traducciones el 2026-11-21
`descărcare imediată` · `ghid pdf` · `ghid practic` · `fișe de lucru` · `hărți mentale` ·
`modele editabile` · `tabel excel` · `acces imediat` · `acces pe viață` · `curs video` ·
`ghid ilustrat` · `checklist pdf` · `carte digitală` · `pachet digital` · `primești pe email` ·
`ghid complet` · `ghid pas cu pas` · `manual practic` · `curs înregistrat` · `minicurs` · `mini-curs` ·
`șabloane editabile` · `planner printabil` · `fișiere printabile` · `caiet de exerciții` ·
`fișe de recapitulare` · `rezumat pdf` · `notițe pdf` · `ebook complet` · `kit digital` ·
`descarcă ghidul` · `livrare instant pe email` · `doar 39 lei` · `doar 59 lei` · `doar 99 lei` ·
`preț de lansare` · `format pdf` · `imediat după plată` · `lei în loc de` · `printezi acasă` ·
`descarcare imediata` · `fise de lucru`

**Polaco (ESTE: PL)** — revisadas el 2026-11-21
`natychmiastowe pobranie` · `poradnik pdf` · `e-book pdf` · `praktyczny poradnik` · `karty pracy` ·
`mapy myśli` · `gotowe szablony` · `arkusz excel` · `arkusz w excelu` · `natychmiastowy dostęp` ·
`dostęp dożywotni` · `kurs wideo` · `ilustrowany poradnik` · `checklista pdf` · `produkt cyfrowy` ·
`otrzymasz mailem` · `poradnik krok po kroku` · `kompletny poradnik` · `nagrany kurs` · `minikurs` ·
`planer do druku` · `do wydruku` · `szablony canva` · `ćwiczenia pdf` · `fiszki do druku` ·
`notatki pdf` · `ściąga pdf` · `ebook poradnik` · `pobierz poradnik` · `dostęp od ręki` ·
`tylko 49 zł` · `materiały do pobrania` · `zestaw szablonów` · `gotowy plan` · `w formacie pdf` ·
`natychmiast po zakupie` · `zł zamiast` · `poradnik do pobrania`

**Checo (ESTE: CZ)** — revisadas el 2026-11-21
`okamžité stažení` · `průvodce pdf` · `e-kniha pdf` · `praktický průvodce` · `pracovní listy` ·
`myšlenkové mapy` · `hotové šablony` · `tabulka v excelu` · `excelová tabulka` · `okamžitý přístup` ·
`doživotní přístup` · `videokurz` · `ilustrovaný průvodce` · `checklist pdf` · `digitální balíček` ·
`pošleme e-mailem` · `průvodce krok za krokem` · `kompletní průvodce` · `kurz ze záznamu` · `minikurz` ·
`e-book ke stažení` · `plánovač k tisku` · `k vytištění` · `šablony canva` · `šablony v canvě` ·
`pracovní sešit` · `kartičky k tisku` · `výpisky pdf` · `tahák pdf` · `e-book průvodce` ·
`stáhněte si e-book` · `stáhni si e-book` · `hotový plán` · `jen 299 Kč` · `sada šablon` ·
`materiály ke stažení` · `ve formátu pdf` · `ihned po zaplacení` · `Kč místo` · `příručka pdf`

**Húngaro (ESTE: HU)** — revisadas el 2026-11-21
`azonnali letöltés` · `pdf útmutató` · `e-könyv pdf` · `gyakorlati útmutató` · `feladatlapok` ·
`gondolattérképek` · `kész sablonok` · `excel táblázat` · `azonnali hozzáférés` · `örökös hozzáférés` ·
`videótanfolyam` · `illusztrált útmutató` · `checklist pdf` · `e-mailben küldjük` ·
`lépésről lépésre útmutató` · `teljes útmutató` · `videós kurzus` · `minikurzus` · `nyomtatható pdf` ·
`nyomtatható planner` · `canva sablonok` · `munkafüzet pdf` · `tanulókártyák` · `jegyzetek pdf` ·
`tételek pdf` · `puska pdf` · `e-könyv útmutató` · `letölthető pdf` · `azonnal letölthető` ·
`csak 4990 Ft` · `csak 4.990 Ft` · `sabloncsomag` · `étrend pdf` · `edzésterv pdf` · `digitális termék` ·
`pdf formátumban` · `vásárlás után azonnal` · `Ft helyett` · `nyomtatható feladatlapok`

**Japonés (ASIA: JP)** — 2026-12-01, revisadas por revisor-traducciones (de 30 quedaron 18, más 5 propuestas suyas)
`PDF ダウンロード` · `印刷して使える` · `テンプレート集` · `ワークシート` · `早見表` · `図解でわかる` · `一覧表 PDF` ·
`チェックリスト PDF` · `問題集 PDF` · `過去問 解説` · `まとめノート` · `完全ガイド` · `書き込み式 シート` · `PDF教材` ·
`すぐに使える テンプレート` · `買い切り` · `視聴期限なし` · `プリント 教材` · `完全マニュアル` · `ノウハウ PDF` ·
`Notion テンプレート` · `Canva テンプレート` · `PDF版`

**Chino tradicional (ASIA: TW)** — 2026-12-01, revisadas (de 25 quedaron 18, más 5 propuestas). Vocabulario de Taiwán, nunca simplificado
`PDF 下載` · `可列印` · `模板` · `範本 下載` · `學習單` · `懶人包 PDF` · `心智圖` · `電子書 PDF` · `講義 PDF` · `考古題 PDF` ·
`題庫 PDF` · `筆記 PDF` · `速查表` · `檢查清單` · `教案` · `手冊 PDF` · `一次買斷` · `永久觀看` · `電子檔` · `數位商品` ·
`Notion 模板` · `GoodNotes 模板` · `線上課程`

**Coreano (ASIA: KR)** — 2026-12-01, revisadas (de 22 quedaron 14, más 5 propuestas)
`PDF 다운로드` · `출력용` · `템플릿` · `양식 다운로드` · `워크시트` · `요약노트` · `PDF 전자책` · `기출문제 PDF` ·
`체크리스트 PDF` · `교안` · `플래너 PDF` · `핵심정리` · `평생 소장` · `즉시 다운로드` · `굿노트 속지` · `노션 템플릿` ·
`디지털 플래너` · `인쇄용 PDF` · `온라인 클래스`

> **Espacios en japonés y chino (ASIA).** Los anuncios en japonés y chino no llevan espacios. No está comprobado
> si la Biblioteca trata `PDF 教材` y `PDF教材` como lo mismo. La primera corrida ASIA prueba una huella con y sin
> espacio y lo anota en `cazas/nube/log-nube.md`, una sola vez por idioma. **Sacadas por el revisor** (no volver a
> cargarlas): las que traen academias o institutos presenciales (指導案, 학습지, 요양보호사, 보모 證照), servicios
> locales (mudanzas, bodas, posparto), apps y plataformas (マインドマップ, 電子書 sola, 전자책 sola), productos físicos
> (印刷用シート, 暗記カード) y ganchos de venta directa de cosmética (今だけ 1,980円).

> **Diacríticos y flexión (RO, PL, CZ, HU).** No está comprobado si el buscador de la Biblioteca ignora los
> diacríticos o reconoce las formas flexionadas (`Excelu`, `jegyzetek`). Si una huella con diacríticos da
> cero, probá antes la variante sin diacríticos (`descarcare imediata`) y anotá en `cazas/nube/log-nube.md`
> qué pasó, una sola vez por idioma: así queda resuelto para las próximas corridas.


> Las huellas de precio y de plataforma (`hotmart`, `R$ 27`, `doar 39 lei`) son anchas: sirven para leer
> nombres de página, no para medir. Se cuentan después con `page_ids` + `countries`.

## 2. Moldes que ya ganaron (estructura del producto)

Lo que se repite en los ganadores del cerebro. Se cruza con un tema de §3 y se busca nativo.

| Molde | Ejemplo que ganó | Cómo se busca (EN / ES / PT) |
|---|---|---|
| El tema **en imágenes** | Wiring Regs in Pictures | `<tema> in pictures` / `<tema> en imágenes` / `<tema> em imagens` |
| El tema **hecho visual** | Journeyman Exam Made Visual | `<tema> made visual` / `<tema> visual` / `<tema> visual` |
| **150+ mapas mentales** | Cybersecurity Mind Maps | `<tema> mind maps` / `mapas mentales <tema>` / `mapas mentais <tema>` |
| **Fichas o tarjetas visuales** | +200 Visual Cards for UK Electricians | `<tema> visual cards` / `fichas <tema>` / `fichas <tema>` |
| **Todo en una página** | The French past on one page | `<tema> one page` / `<tema> en una página` / `<tema> numa página` |
| **Atlas** del tema | Building Defects Atlas | `<tema> atlas` / `atlas de <tema>` / `atlas de <tema>` |
| **Kit de papeles** de un momento de vida | Leave It Sorted · My Estate Kit · Dosarul Familiei | `<momento> kit` / `kit <momento>` / `kit <momento>` |
| **Banco de preguntas** de examen | Concorsi in Mappe | `<examen> practice questions` / `preguntas <examen>` / `questões <examen>` |
| **Plantillas listas** para un oficio | — | `<oficio> templates` / `plantillas <oficio>` / `modelos <oficio>` |
| **Guía paso a paso** de un trámite | — | `<trámite> step by step` / `<trámite> paso a paso` / `<trámite> passo a passo` |
| **Guiones palabra por palabra** (sumado 2026-11-23) | — | `<tema> scripts` / `guiones <tema>` / `scripts prontos <tema>` |
| **Cartas y formularios listos** (sumado 2026-11-23) | — | `<tema> letter templates` / `modelos de carta <tema>` / `modelos prontos <tema>` |
| **Códigos de falla** de un equipo (sumado 2026-11-23) | — | `<equipo> error codes` / `códigos de error <equipo>` / `códigos de erro <equipo>` |
| **Guía de identificación** (sumado 2026-11-23) | — | `<tema> identification guide` / `guía de identificación <tema>` / `guia de identificação <tema>` |
| **Plan de N semanas** (sumado 2026-11-23) | — | `12-week <tema> plan` / `plan de 12 semanas <tema>` / `plano de 12 semanas <tema>` |
| **Precios y presupuestos de un oficio** (sumado 2026-11-23) | — | `<oficio> pricing guide` / `lista de precios <oficio>` / `planilha de precificação <oficio>` |
| **Manual de procesos (SOP)** de un negocio (sumado 2026-11-23) | — | `<negocio> SOP templates` / `manual de procesos <negocio>` / `manual de processos <negocio>` |
| **Diccionario visual** (sumado 2026-11-23) | — | `<tema> visual dictionary` / `diccionario visual <tema>` / `dicionário visual <tema>` |

## 3. Temas para cruzar con los moldes

En español; cada sesión los pasa a su idioma nativo. **Saltá los que ya son nodo en `cazas/cola.md`**
(hoy la cola está cargada de profesiones, exámenes e idiomas: priorizá los demás grupos).

- **Oficios y técnicos:** electricista, fontanero, soldador, carpintero, HVAC y climatización, mecánico,
  chapa y pintura, albañil, techador, jardinero y paisajista, cerrajero, técnico de paneles solares,
  instalador de cámaras, técnico de celulares, tatuador, barbero, manicura, maquilladora, esteticista.
- **Salud y cuidado (no clínico):** auxiliar de enfermería, técnico en farmacia, cuidador de personas
  dependientes (solo papeles y rutinas, nunca actividades para adultos mayores), primeros auxilios,
  anatomía para estudiantes, masaje, drenaje linfático, fisioterapia para estudiantes, nutrición deportiva.
- **Exámenes y certificaciones fuera de lo ya cazado:** carnet de conducir, camionero y CDL, piloto
  privado, drones, guardia de seguridad, socorrista, agente inmobiliario, seguros, contador y
  certificaciones contables, ciberseguridad, AWS y nube, Excel avanzado, ciudadanía y test de idioma
  para visa.
- **Dinero y trabajo:** presupuesto familiar, salir de deudas, impuestos de autónomo, facturación de
  freelance, CV y entrevistas, LinkedIn, ventas por WhatsApp, atención al cliente, Excel para pymes,
  emprender desde casa, alquiler por temporada, reventa.
- **Hogar y vida práctica:** orden y limpieza, reformas, mantenimiento del auto, huerta, plantas de
  interior, ahorro de energía, mudanza, organización de papeles.
- **Mascotas:** adiestramiento de perros, cachorros, gatos, peces y acuarios, aves, caballos,
  peluquería canina, alimentación natural de mascotas.
- **Hobbies y habilidades (no manualidades):** fotografía con el celular, edición de video, dibujo
  digital, música y guitarra, ajedrez, pesca, caza deportiva, camping, ciclismo, running, gimnasio en
  casa, yoga, defensa personal, oratoria, escritura, memoria, lectura rápida.
- **Estudio:** técnicas de estudio, química, física, matemática de secundaria, historia, biología,
  programación para principiantes, inteligencia artificial para el trabajo.
- **Familia (fuera de neurokids):** embarazo semana a semana, primer año del bebé, lactancia,
  organización de la boda, divorcio y custodia, finanzas en pareja.

**Sumados el 2026-11-23 para EN y ES (pedido de Carlos: nichos y productos que todavía no tocamos).**
Ninguno es nodo de la cola. Van primero que los grupos de arriba en EN y ES, con la misma regla de 15 días.
Los marcados 🇺🇸 solo existen en EE. UU.: en GB, CA y AU se buscan con su equivalente local o se saltan.
- **Exámenes de salud y oficio (EN):** NCLEX 🇺🇸, CNA exam 🇺🇸, phlebotomy, medical coding, EMT, ASVAB 🇺🇸,
  GED 🇺🇸, HVAC certification, electrician exam (solo como examen; el oficio ya es nodo).
- **Papeles y dinero (EN):** credit repair y dispute letters 🇺🇸, VA disability claim 🇺🇸, FAFSA 🇺🇸,
  LLC formation 🇺🇸, small business bookkeeping, self-employed taxes, landlord forms, contractor estimates.
- **Papeles y dinero (ES, sobre todo 🇲🇽):** pensión IMSS (Ley 73, Modalidad 40), crédito Infonavit,
  declaración anual SAT, facturación electrónica (CFDI), jubilación ISSSTE, trámites de pensión en 🇨🇴 y 🇨🇱.
- **Campo y animales de granja (ES, 🇨🇴🇲🇽🇵🇪):** piscicultura (tilapia, trucha), cuyes, gallinas ponedoras,
  apicultura, porcicultura, ganadería, hidroponía, cultivo de hongos, café, cacao y aguacate.
- **Naturaleza e identificación (EN):** mushroom foraging, wild edible plants, backyard chickens, homesteading,
  beekeeping, tiny house plans, birds, trees.
- **Estudiantes universitarios fuera de lo ya cazado (ES):** odontología, veterinaria, arquitectura,
  obstetricia, nutrición clínica (medicina, psicología, anatomía, farmacología e ingeniería ya son nodos).
- **Salud mental no clínica (EN y ES; ESTE ya la tiene):** CBT y DBT worksheets / fichas de terapia
  cognitiva, anxiety workbook / cuaderno de ansiedad, shadow work, grief workbook / duelo, autoestima.
- **Software técnico:** AutoCAD, Revit, Power BI, SolidWorks, SQL, prompts de ChatGPT por profesión.
- **Oficios y belleza nuevos:** mecánica de motos, electricidad automotriz, línea blanca (lavadoras,
  heladeras), técnico de computadoras, tablaroca y drywall, extensiones de pestañas, microblading,
  colorimetría capilar, appliance repair, motorcycle repair.
- **Emigrar (ES):** mudarse a España, Canadá o EE. UU. con papeles, homologar el título, visa de trabajo.

## 4. Momentos de vida (el eje que más rindió y menos se miró)

Un momento de vida trae papeles, decisiones y miedo: el molde «kit de papeles» o «guía paso a paso».
Ejemplo que ganó: Leave It Sorted (herencia) → My Estate Kit 37/37 en 🇬🇧 y Dosarul Familiei en 🇷🇴.

herencia y testamento · muerte de un familiar y trámites · divorcio · casamiento · mudanza ·
emigrar y visa · volver al país · comprar una casa · alquilar por primera vez · primer empleo ·
despido · jubilación · abrir un negocio · cerrar un negocio · primer bebé · adoptar · cuidar a un
padre dependiente (papeles y dinero) · sacar el carnet de conducir · ir a la universidad ·
diagnóstico de una enfermedad crónica (organización, no tratamiento) · accidente de tránsito ·
demanda o juicio chico · deudas y embargos · robo de identidad · emergencias del hogar.

Sumados el 2026-11-23 (EN y ES): independizarse y el primer departamento · fiesta de XV años ·
baby shower · graduación · cambio de carrera · volver a estudiar de adulto · tramitar la pensión (IMSS, ISSSTE) ·
salir del ejército y los beneficios de veterano 🇺🇸 · pedir ayuda financiera para la universidad (FAFSA 🇺🇸) ·
comprar el primer auto · emigrar con hijos · tratamiento de fertilidad (organización y gastos, no tratamiento) ·
pérdida de una mascota · quiebra · desalojo · nido vacío.

## 5. Fábrica de keywords (filtradas por potencial)

Tanda del **2026-11-29** (pedido de Carlos: «Quiero descubrir cosas nuevas y diferentes»). Salieron de Google Trends
sembrado con temas concretos (búsquedas en alza de los últimos 3 meses), del calendario de exámenes y concursos con
fecha, de profesiones reguladas y de cruces nuevos. Cada una pasó el **filtro de potencial** (3 de 5: alguien paga ·
urgencia o fecha · se produce en PDF · no es excluido ni molde ganado · 2-3 palabras nativas), se cruzó contra lo ya
usado y la revisó el agente revisor-traducciones (38 correcciones, 11 sacadas). **Van tal cual, sin agregarles
palabras.** «Exploración» = motor 5; «vecino» = motor 2 (estudio para exámenes con fecha, el molde que ya ganó).

**Inglés (EN: US, GB, CA, AU)**
- *exploración* (28): `furnace error codes` · `hvac fault codes` · `washer error codes` · `appliance error codes` · `boiler fault codes` · `heat pump troubleshooting` · `dbt skills workbook` · `anger management workbook` · `adhd planner` · `risk assessment templates` · `method statement template` · `contractor invoice templates` · `landlord inspection checklist` · `haccp templates` · `daycare forms` · `cleaning business templates` · `lawn care business plan` · `notary signing agent` · `truck dispatcher course` · `genealogy research guide` · `car maintenance log` · `rv maintenance checklist` · `boat maintenance log` · `homeschool curriculum` · `grant writing templates` · `visa interview questions` · `food truck business plan` · `airbnb host guidebook`
- *vecino* (10): `medical assistant exam` · `phlebotomy exam` · `pharmacy technician exam` · `rbt exam` · `emt exam` · `med surg certification` · `pmp exam` · `gcse revision` · `macbeth revision` · `health social care revision`

**Portugués (BR y PT; las marcadas 🇵🇹 solo en Portugal)**
- *exploración* (31; las dos últimas sumadas el 2026-11-30, de la lista de EXTJUANF): `códigos de erro ar condicionado` · `apostila de refrigeração` · `planilha controle financeiro` · `modelos segurança do trabalho` · `modelos de laudo` · `petições prontas` · `procedimento operacional padrão` · `manual de boas práticas` · `checklist de obra` · `planilha orçamento obra` · `diagnóstico automotivo` · `dinâmicas de grupo` · `declarar imposto de renda` · `cidadania portuguesa` · `morar em Portugal` · `planilha controle de estoque` · `aluguel por temporada` · `vender na Shopee` · `nota fiscal MEI` · `modelos de procuração` · `adestramento de cães` · `instalador solar` · `abrir delivery` · `manual do síndico` · 🇵🇹 `folha de cálculo finanças` · 🇵🇹 `segurança no trabalho` · 🇵🇹 `controlo de stock` · 🇵🇹 `alojamento local` · 🇵🇹 `treino de cães` · `materiais para psicólogos` · `devocional digital`
- *vecino* (12): `concurso IBGE` · `concurso PRF` · `concurso Petrobras` · `concurso Câmara` · `oficial de justiça` · `concurso Detran` · `segurança do trabalho concurso` · `exame nacional português` · `exame nacional matemática` · `exame de código` · `concurso Banco do Brasil` · `concurso Correios`

**Francés (EU: FR, BE, CH)**
- *exploración* (25): `codes erreur pompe à chaleur` · `modèle fiche de paie` · `lettres types` · `modèle facture artisan` · `modèle devis artisan` · `document unique DUERP` · `plan de maîtrise sanitaire` · `guide auto-entrepreneur` · `agrément assistante maternelle` · `carnet d'entretien` · `exercices TCC` · `gestion de la colère` · `parentalité positive` · `scripts de vente` · `script prospection téléphonique` · `immigrer au Canada` · `codes erreur lave-linge` · `codes défaut voiture` · `business plan modèle` · `règlement intérieur modèle` · `dossier de subvention` · `ouvrir micro-crèche` · `ouvrir un food truck` · `recherche généalogique` · `vendre sur Vinted`
- *vecino* (10): `concours attaché territorial` · `concours ATSEM` · `concours finances publiques` · `concours gendarmerie` · `police municipale concours` · `concours adjoint administratif` · `concours douanes` · `examen VTC` · `concours aide-soignant` · `code de la route`

**Italiano (EU: IT, CH)**
- *exploración* (23): `codici errore caldaia` · `codici errore lavatrice` · `codici errore condizionatore` · `documento valutazione rischi` · `manuale HACCP` · `fac simile lettere` · `contratti fac simile` · `modello preventivo lavori` · `guida regime forfettario` · `guida 730 precompilato` · `cittadinanza italiana` · `ricerca antenati` · `gestione della rabbia` · `terapia cognitivo comportamentale` · `educazione cinofila` · `script di vendita` · `codici errore auto` · `business plan esempio` · `modulistica condominio` · `aprire un B&B` · `guida affitti brevi` · `vendere su Vinted` · `guida ISEE`
- *vecino* (11): `concorso INPS` · `concorso Agenzia Entrate` · `concorso carabinieri` · `concorso polizia penitenziaria` · `concorso vigili del fuoco` · `concorso RIPAM` · `concorso scuola` · `esame avvocato` · `concorso infermieri` · `concorso OSS` · `corso amministratore condominio`

> En Brasil, «planilha» y «apostila» son las palabras del material digital; en Portugal, «folha de cálculo». Si una
> keyword da cero, probá la variante sin tilde y anotalo en `log-nube.md`. «concorso infermieri» reemplaza al «esame di
> stato», que el revisor marcó para verificar.

**Segunda tanda (2026-11-29, Carlos: «Sí, armala»).** Agrega español, alemán, neerlandés y el Este; con esto los
11 idiomas tienen lista. Se usaron 20 consultas a Trends. El revisor hizo dos pasadas y sacó 62 de 222: en estos
idiomas, las keywords de trámites, alquileres, emigrar, genealogía, apps y tests oficiales gratis traían gestorías,
agencias, ofertas de empleo o la propia plataforma. Las banderas marcan las variantes que valen solo en ese país.

**Español (ES: CO, MX, ES, CL, PE)**
- *exploración* (26): `códigos error lavadora` · 🇲🇽 `códigos error minisplit` · 🇪🇸 `códigos error caldera` · 🇨🇴 `formato cuenta de cobro` · `formatos jurídicos` · 🇲🇽 `precios unitarios` · 🇲🇽 `formatos NOM-035` · `preguntas entrevista visa` · `vender en Mercado Libre` · `curso Airbnb` · `abrir guardería` · 🇪🇸 `abrir escuela infantil` · `negocio de limpieza` · `abrir cafetería` · 🇪🇸 `montar cafetería` · `plan de negocios` · 🇪🇸 `plan de negocio` · `negocio food truck` · `control de la ira` · `disciplina positiva` · `bitácora de mantenimiento` · `crianza de codornices` · `cría de conejos` · `curso uñas acrílicas` · `coctelería profesional` · `llamadas en frío`
- *vecino* (19): 🇲🇽 `examen UNAM` · 🇲🇽 `examen EXANI` · 🇲🇽 `examen EGEL` · 🇲🇽 `examen ENARM` · 🇲🇽 `simulacro ENARM` · 🇲🇽 `admisión UDG` · 🇪🇸 `oposiciones auxiliar administrativo` · 🇪🇸 `oposiciones Correos` · 🇪🇸 `auxilio judicial` · 🇪🇸 `oposiciones Policía Nacional` · 🇪🇸 `oposiciones Guardia Civil` · 🇪🇸 `oposiciones magisterio` · 🇪🇸 `oposiciones TCAE` · 🇪🇸 `examen CCSE` · 🇨🇴 `preicfes` · 🇨🇴 `concurso docente` · 🇨🇱 `prueba PAES` · 🇨🇱 `ensayo PAES` · 🇵🇪 `examen San Marcos`

**Alemán (EU: DE, AT, CH)**
- *exploración* (18): `Fehlercodes Wärmepumpe` · `Fehlercodes Waschmaschine` · 🇩🇪 `Pflegegrad Ratgeber` · 🇩🇪 `Widerspruch Pflegegrad Muster` · 🇦🇹 `Pflegegeld Ratgeber` · 🇩🇪 `Schwerbehindertenausweis beantragen` · 🇩🇪 `Erwerbsminderungsrente Ratgeber` · `Kleinunternehmer Ratgeber` · `Gefährdungsbeurteilung Vorlage` · `HACCP Konzept` · `Foodtruck gründen` · `Tagesmutter werden` · `Ahnenforschung Anleitung` · `Wohnmobil Checkliste` · `Auswandern Ratgeber` · `Kaltakquise Leitfaden` · `Hühnerhaltung Anfänger` · `Pilze bestimmen`
- *vecino* (11): 🇩🇪 `IHK Prüfung` · 🇩🇪 `AEVO Prüfung` · 🇩🇪 `Sachkundeprüfung 34a` · 🇩🇪 `Heilpraktiker Prüfung` · 🇩🇪 `DTZ Prüfung` · `Jagdschein` · 🇩🇪 `Jägerprüfung` · `Fischereischein` · `Fischereiprüfung` · `Sportbootführerschein` · `Bilanzbuchhalter Prüfung`

**Neerlandés (EU: NL, BE)**
- *exploración* (16): `foutcodes warmtepomp` · `foutcodes wasmachine` · 🇳🇱 `starten als zzp'er` · 🇧🇪 `starten als zelfstandige` · `foodtruck starten` · `positief opvoeden` · `koude acquisitie` · `kippen houden` · `paddenstoelen determineren` · `omgaan met boosheid` · `DGT vaardigheden` · 🇳🇱 `hygiënecode horeca` · 🇧🇪 `autocontrolegids horeca` · `camper checklist` · `businessplan schrijven` · 🇧🇪 `huisonderwijs`
- *vecino* (6): `theorie examen` · 🇳🇱 `inburgeringsexamen` · 🇳🇱 `KNM examen` · 🇳🇱 `NT2 examen` · `VCA examen` · `eindexamen oefenen`

**Rumano (ESTE: RO)**
- *exploración* (10): `coduri eroare centrală` · `disciplină pozitivă` · `creștere găini` · `creștere iepuri` · `creștere prepelițe` · `recunoaștere ciuperci` · `gestionarea furiei` · `model plan HACCP` · `script vânzări` · `plan de afaceri`
- *vecino* (8): `examen rezidențiat` · `examen titularizare` · `pregătire bacalaureat` · `evaluare națională` · `examen notariat` · `examen barou` · `grile ANRE` · `examen INM`

**Polaco (ESTE: PL)**
- *exploración* (13): `kody błędów pieca` · `kody błędów pralki` · `kody błędów klimatyzacji` · `wzory pism urzędowych` · `pozytywna dyscyplina` · `hodowla kur` · `hodowla przepiórek` · `rozpoznawanie grzybów` · `zarządzanie gniewem` · `dokumentacja HACCP` · `edukacja domowa` · `skrypty sprzedażowe` · `biznesplan wzór`
- *vecino* (6): `egzamin ósmoklasisty` · `matura matematyka` · `egzamin zawodowy` · `egzamin na aplikację` · `egzamin notarialny` · `egzamin SEP pytania`

**Checo (ESTE: CZ)**
- *exploración* (12): `chybové kódy kotle` · `chybové kódy pračky` · `chybové kódy klimatizace` · `respektující výchova` · `chov slepic` · `chov křepelek` · `určování hub` · `zvládání vzteku` · `HACCP dokumentace` · `domácí vzdělávání` · `prodejní skripty` · `podnikatelský plán`
- *vecino* (6): `přijímačky z matematiky` · `přijímačky z češtiny` · `maturita z češtiny` · `test z reálií` · `čeština pro trvalý pobyt` · `úřednická zkouška`

**Húngaro (ESTE: HU)**
- *exploración* (11): `kazán hibakódok` · `mosógép hibakódok` · `klíma hibakódok` · `pozitív nevelés` · `tyúktartás kezdőknek` · `fürjtartás` · `gombahatározó` · `dühkezelés` · `HACCP kézikönyv` · `értékesítési szkript` · `üzleti terv`
- *vecino* (4): `érettségi tételek` · `emelt érettségi` · `központi felvételi` · `MNB vizsga`

> Para mirar en la primera corrida: `businessplan schrijven` (puede traer plantillas gratis de la KvK y los bancos),
> `edukacja domowa` (escuelas online con matrícula) y las `oposiciones` (en 2026-11-21, `temario oposiciones esquemas`
> trajo 80 % academias). En checo la búsqueda no lematiza: van en la forma declinada que usan los anuncios.

**Refuerzo del Este (2026-11-29, Carlos: «Mejoremos el punto flojo»).** El Este había quedado con 10-13 de
exploración por idioma (una semana). Se suman 51 keywords, que salieron de Trends («para principiantes»,
«curso online») y de moldes que pasaron en otros idiomas. El revisor sacó 13 de 64: meditación, running y dron
traían contenido gratis o la venta del aparato, y los cursos de oficio acreditados son formaciones caras. En
música, ajedrez y dibujo, «para principiantes» traía tiendas, así que van como «curso … online».

**Rumano (ESTE: RO)**
- *exploración* (12): `curs chitară online` · `curs pian online` · `curs șah online` · `curs desen online` · `calistenie începători` · `curs prenatal online` · `somnul bebelușului` · `diversificare bebeluș` · `ADHD la adulți` · `curs Excel` · `comportament pisici` · `planner nuntă printabil`
- *vecino* (1): `grile manager transport`

**Polaco (ESTE: PL)**
- *exploración* (13): `kurs gitary online` · `nuty na pianino` · `kurs szachów online` · `kurs rysunku online` · `plan kalisteniki` · `szkoła rodzenia online` · `sen niemowlaka` · `rozszerzanie diety` · `kurs Excel` · `kurs kadrowo-płacowy` · `kurs spedytora` · `zachowanie kota` · `planer ślubny PDF`
- *vecino* (1): `certyfikat kompetencji zawodowych`

**Checo (ESTE: CZ)**
- *exploración* (12): `kurz kytary online` · `noty na klavír` · `šachy online kurz` · `kurz kreslení online` · `kalistenika pro začátečníky` · `předporodní kurz online` · `spánek miminka` · `zavádění příkrmů` · `ADHD v dospělosti` · `kurz Excelu` · `chování koček` · `svatební plánovač PDF`
- *vecino* (1): `odborná způsobilost dopravce`

**Húngaro (ESTE: HU)**
- *exploración* (10): `online gitár tanfolyam` · `online sakk tanfolyam` · `online rajztanfolyam` · `online szülésfelkészítő` · `baba alvás` · `hozzátáplálás` · `felnőttkori ADHD` · `Excel tanfolyam` · `macska viselkedés` · `nyomtatható esküvői tervező`
- *vecino* (1): `szakmai irányító vizsga`

> Para mirar en la primera corrida: `szkoła rodzenia online` (muchas son gratis por el NFZ) y `szakmai irányító vizsga`
> (la preparación es sobre todo presencial). Con este refuerzo el Este suma 93 de exploración: unas dos semanas a 6 por corrida.

**Japonés (ASIA: JP)** — 2026-12-01, revisadas por revisor-traducciones (sin pasar por Trends)
- *vecino* (15): `宅建 過去問` · `簿記3級` · `看護師国家試験` · `保育士試験` · `FP3級` · `登録販売者 試験` · `管理栄養士 国家試験` · `介護福祉士 試験` · `電気工事士 過去問` · `危険物 乙4` · `行政書士 試験` · `ITパスポート` · `社労士 試験` · `理学療法士 国家試験` · `薬剤師 国家試験`
- *exploración* (6): `ねんねトレーニング` · `犬 しつけ` · `子育て 声かけ` · `英会話 フレーズ集` · `中学英語 文法` · `心理カウンセラー 資格`

**Chino tradicional (ASIA: TW)**
- *vecino* (10): `公職 考古題` · `國考 筆記` · `多益 單字` · `學測 筆記` · `會考 複習` · `護理師 國考` · `社工師 考試` · `不動產經紀人 考試` · `記帳士 考試` · `導遊 領隊 考試`
- *exploración* (4): `育兒 懶人包` · `日文 自學` · `韓文 自學` · `狗狗 訓練`

**Coreano (ASIA: KR)**
- *vecino* (10): `공무원 기출` · `토익 단어` · `수능 요약노트` · `한능검` · `공인중개사 기출` · `전기기사 필기` · `사회복지사 1급` · `간호사 국시` · `컴활 1급` · `정보처리기사 필기`
- *exploración* (5): `굿노트 가계부` · `심리상담사 자격증` · `영어회화 패턴` · `일본어 독학` · `강아지 훈련`

> **Tanda 2 de Asia (2026-12-01, abajo):** Google Trends de los últimos 3 meses en JP, TW y KR (18 consultas, 90 créditos),
> más el calendario de exámenes; la revisó revisor-traducciones (82 → 60 tal cual, 7 corregidas, 15 sacadas). En los
> exámenes de Japón y Corea es probable que dominen las plataformas grandes (スタディング, ユーキャン, 해커스, 공단기): se
> cuentan igual, sin suponer. **Sacadas, no volver a cargarlas:** exámenes con curso presencial obligatorio (美容師,
> 整理師, 社區總幹事), franquicias y apertura de locales (飲食店 開業, 餐飲 開店, 카페 창업), vender en Shopee / Smart Store /
> Coupang (captan por LINE o KakaoTalk), nudos de pesca (gratis y tiendas), plantillas de manuales (apps), 在家自學 (niños).

**Japonés (ASIA: JP) — tanda 2**
- *exploración* (12): `足つぼ 図解` · `ツボ 早見表` · `ストレッチ 図解` · `筋トレ メニュー表` · `ゴルフ スイング 図解` · `果樹 剪定 図解` · `家庭菜園 栽培カレンダー` · `ギター 独学 教材` · `営業 トーク スクリプト` · `クレーム対応 マニュアル` · `接客 マニュアル` · `手話 独学`
- *vecino* (14): `愛玩動物看護師 国家試験` · `臨床検査技師 国家試験` · `作業療法士 国家試験` · `歯科衛生士 国家試験` · `医療事務 独学` · `応用情報 過去問` · `基本情報 過去問` · `英検 ライティング` · `英検 準2級` · `小学校教員 資格認定試験` · `インテリアコーディネーター 独学` · `MOS 独学` · `漢検 過去問` · `給水装置工事主任技術者 過去問`

**Chino tradicional (ASIA: TW) — tanda 2**
- *exploración* (10): `鋼琴 自學 教材` · `吉他 自學 教材` · `重訓 菜單` · `穴位 圖解` · `伸展 圖解` · `果樹 修剪` · `銷售 話術` · `客訴 處理 SOP` · `手語 自學` · `微積分 自學`
- *vecino* (11): `備審資料 模板` · `理財規劃 證照` · `信託 證照` · `職安 考古題` · `TQC 證照` · `學測 英文作文` · `營養師 國考` · `物理治療 國考` · `藥師 國考` · `醫檢師 國考` · `放射師 國考`

**Coreano (ASIA: KR) — tanda 2**
- *exploración* (9): `기타 독학 교재` · `피아노 독학 교재` · `그림 독학 교재` · `지압 혈자리` · `스트레칭 루틴` · `과일나무 가지치기` · `영업 화법` · `고객 응대 매뉴얼` · `수어 독학`
- *vecino* (11): `GSAT 기출` · `인적성 기출` · `NCS 기출` · `SKCT 기출` · `JLPT N3 기출` · `임용고시 기출` · `SQLD 기출` · `ADsP 기출` · `ITQ 기출` · `토익스피킹 템플릿` · `검정고시 기출`

> Con las dos tandas, Asia tiene **46 de exploración** (unas 7-8 corridas a 6 por día) y **71 vecino**. Lengua de señas
> (手話, 手語, 수어) salió en alza en los tres países: es el molde de [[50-aulas-prontas-de-libras]] 🇧🇷. Cuando la nube
> avise «huellas agotadas» en japonés, chino o coreano, Carlos pide otra tanda.

### Tanda 3 de Asia (2026-12-01) — nichos con demanda probada

Pedido de Carlos: «100 keywords más por país, buscando nichos que sí tengan demanda». Base: Northpage vende en 🇯🇵 y 🇰🇷
**material de trabajo para profesionales** (atlas para psicólogos JP 30/40 y KR 20/22, anatomía para instructores de pilates
JP 16/20 con anuncios de hasta 26 días, ejercicios de natación para profesores JP 20/21, kit para esteticistas JP 20/26), el
mismo molde que ganó en los otros mercados (enfermería, logopedas, docentes de nivel inicial, electricistas). Trends de 3 meses
por público (9 consultas): 🇹🇼 幼兒園 教案 es lo más buscado dentro de planes de clase y crecen los de fechas especiales; 🇰🇷 필라테스 강사
y el examen de enfermería; 🇯🇵 保育士試験 y 看護師国家試験. Siete públicos: psicología y consejería · instructores y entrenadores ·
belleza · enfermería y salud · docentes y cuidado infantil · oficios y oficina · idiomas. Revisadas por revisor-traducciones en
tres tandas (de 419 quedaron 371). **Sacadas, no volver a cargarlas:** las que traen formación presencial obligatoria o
academias de belleza (美睫, 美甲, 속눈썹, 왁싱, 반영구), estudios y clases locales (マシンピラティス, 배드민턴 레슨, 跆拳道 教學), ofertas
de empleo (訪問看護, 歯科助手, 병원 코디네이터), apps (TOEIC 単語), servicios de diagnóstico (パーソナルカラー) y lo pegado a nichos
excluidos (情緒 圖卡, 遊戲治療 por 早療; 照顧服務員 por adultos mayores). **Truco que salió de la revisión:** en TW «教學» trae
academias; «教案», «訓練菜單» y «學習單» apuntan al profesional. En KR, «국가자격증» trae cursos subsidiados; «필기 기출» apunta
al material.

**Japonés (ASIA: JP) — tanda 3, nichos con demanda probada (material para profesionales)**
- *exploración* (90): `カウンセリング ワークシート` · `認知行動療法 ワークシート` · `感情 一覧表` · `心理教育 資料` · `カウンセリング 技法` · `傾聴 トレーニング` · `アンガーマネジメント シート` · `マインドフルネス ワークシート` · `愛着理論 図解` · `トラウマ 図解` · `不安 ワークシート` · `心理療法 図解` · `心理検査 解説` · `ピラティス 解剖学` · `ヨガ 解剖学` · `筋肉 図解` · `筋膜リリース 図解` · `機能解剖 図解` · `姿勢評価 シート` · `運動指導 マニュアル` · `少年野球 練習メニュー` · `サッカー 練習メニュー` · `バスケ 練習メニュー` · `テニス 練習メニュー` · `卓球 練習メニュー` · `バレーボール 練習メニュー` · `陸上 練習メニュー` · `水泳 指導法` · `幼児体育 指導` · `ダンス 指導案` · `エステ 技術 教材` · `フェイシャル 手技` · `ネイル 技術 教材` · `アイリスト 技術` · `マツエク 技術` · `ヘアカラー 理論` · `カット 理論` · `化粧品 成分 図解` · `皮膚 構造 図解` · `リンパドレナージュ 手技` · `セラピスト 解剖学` · `看護計画 例` · `看護記録 書き方` · `看護技術 手順` · `新人看護師 ノート` · `薬 早見表` · `検査値 早見表` · `心電図 読み方` · `急変対応 マニュアル` · `輸液 計算` · `解剖生理 図解` · `医療用語 一覧` · `薬理学 図解` · `理学療法 評価` · `作業療法 評価` · `栄養指導 資料` · `介護記録 書き方` · `医療事務 マニュアル` · `保育 指導計画` · `保育 月案` · `保育日誌 書き方` · `連絡帳 書き方` · `幼稚園 指導案` · `学級経営 アイデア` · `学級通信 テンプレート` · `ピアノ講師 教材` · `英会話講師 教材` · `不動産 営業トーク` · `保険営業 トークスクリプト` · `英文法 図解` · `英単語 イメージ` · `韓国語 独学` · `韓国語 文法 まとめ` · `中国語 独学` · `スペイン語 独学` · `メンタルヘルス 研修資料` · `ゴルフ レッスン 教材` · `剣道 指導` · `柔道 指導` · `空手 指導` · `バドミントン 練習メニュー` · `ハンドボール 練習メニュー` · `体幹トレーニング 図解` · `ヘッドスパ 技術` · `アイブロウ 技術` · `骨格診断 資料` · `メイク レッスン 教材` · `小学校 英語 教材` · `音読 プリント` · `計算 プリント`
- *vecino* (37): `公認心理師 試験` · `臨床心理士 試験` · `キャリアコンサルタント 過去問` · `NSCA 問題集` · `ネイリスト 検定` · `アロマ検定` · `看護 国試 まとめ` · `准看護師試験 過去問` · `言語聴覚士 国家試験` · `保育士試験 過去問` · `日本語教員試験` · `日本語教育能力検定` · `第二種電気工事士 過去問` · `施工管理 過去問` · `建築士 過去問` · `測量士補 過去問` · `消防設備士 過去問` · `ボイラー技士 過去問` · `簿記2級` · `マンション管理士 過去問` · `英検 準1級` · `産業カウンセラー 過去問` · `精神保健福祉士 過去問` · `社会福祉士 過去問` · `看護 必修問題` · `救急救命士 過去問` · `診療放射線技師 国家試験` · `臨床工学技士 過去問` · `柔道整復師 国家試験` · `鍼灸 国家試験` · `あん摩マッサージ 国家試験` · `宅建 一問一答` · `社労士 一問一答` · `行政書士 一問一答` · `衛生管理者 過去問` · `TOEIC 文法 図解` · `ハングル検定`

**Chino tradicional (ASIA: TW) — tanda 3, nichos con demanda probada (material para profesionales)**
- *exploración* (70): `諮商 技巧` · `情緒 教案` · `認知行為治療 練習` · `依附 理論` · `焦慮 學習單` · `自我覺察 練習` · `輔導 教案` · `皮拉提斯 解剖學` · `瑜伽 解剖學` · `運動 解剖學` · `筋膜放鬆 圖解` · `籃球 訓練菜單` · `足球 訓練菜單` · `羽球 訓練菜單` · `桌球 訓練菜單` · `游泳 教案` · `幼兒體能 教案` · `舞蹈 教案` · `美容 皮膚學` · `護理 技術 SOP` · `護理 計畫` · `護理 交班單` · `新手護理師 筆記` · `藥物 速查` · `檢驗數值 速查` · `心電圖 判讀` · `解剖生理 筆記` · `藥理 筆記` · `醫檢 筆記` · `幼兒園 教案` · `主題教學 教案` · `節慶 教案` · `萬聖節 教案` · `聖誕節 教案` · `繪本 教案` · `國小 學習單` · `國語 學習單` · `數學 學習單` · `英文 學習單` · `班級經營` · `親師溝通` · `日文 文法整理` · `英文文法 圖解` · `英文單字 圖像記憶` · `華語教學 教材` · `社工 實務 表單` · `諮商 紀錄 範本` · `藝術治療 活動` · `親職教育 教案` · `生涯規劃 教案` · `性平 教案` · `排球 訓練菜單` · `田徑 訓練課表` · `瑜伽 教案` · `核心訓練 圖解` · `急診護理 筆記` · `重症護理 筆記` · `國中 學習單` · `自然 學習單` · `社會 學習單` · `閱讀理解 學習單` · `作文 學習單` · `注音 學習單` · `備課 資料` · `教學 簡報` · `日文 五十音` · `韓文 四十音` · `西班牙文 自學` · `英文 片語` · `英文 會話 句型`
- *vecino* (42): `諮商心理師 考試` · `臨床心理師 考試` · `心理師 國考` · `社工師 考古題` · `健身教練 證照` · `美容 乙級 學科` · `芳療 證照` · `職能治療 國考` · `語言治療 國考` · `呼吸治療 國考` · `教甄 考古題` · `教檢 考古題` · `室內配線 學科` · `建築師 考古題` · `土木技師 考古題` · `消防設備師 考古題` · `會計丙級` · `初階授信 考古題` · `證券營業員 考古題` · `壽險 考古題` · `投信投顧 考古題` · `不動產估價師 考古題` · `日檢 N3` · `日檢 N2` · `韓檢 TOPIK` · `多益 文法` · `華語教師 證照` · `美容 丙級 學科` · `美髮 丙級 學科` · `護理 國考 考古題` · `藥師 國考 筆記` · `醫師 國考 筆記` · `中醫師 國考` · `會計乙級` · `丙級 技術士 學科` · `乙級 技術士 學科` · `電匠 考試` · `冷凍空調 學科` · `初階外匯 考古題` · `理財規劃 考古題` · `全民英檢 中級` · `雅思 寫作`

**Coreano (ASIA: KR) — tanda 3, nichos con demanda probada (material para profesionales)**
- *exploración* (79): `미술치료 자료` · `놀이치료 자료` · `상담 기법` · `감정카드 PDF` · `인지행동치료 워크북` · `마음챙김 활동지` · `애착이론 자료` · `불안 워크북` · `자존감 워크북` · `부모교육 자료` · `필라테스 해부학` · `필라테스 동작 정리` · `요가 해부학` · `운동처방 자료` · `근막이완 기법` · `수영 지도법` · `축구 훈련 프로그램` · `농구 훈련 프로그램` · `유아체육 지도안` · `피부 해부학` · `화장품 성분 정리` · `간호 술기` · `간호 과정` · `신규 간호사 노트` · `약물 정리` · `검사 수치 정리` · `심전도 판독` · `간호 인계장` · `응급 간호` · `해부생리 정리` · `약리학 정리` · `어린이집 교안` · `유치원 교안` · `누리과정 계획안` · `놀이 계획안` · `보육일지 양식` · `관찰일지 예시` · `부모 상담 일지` · `유아 활동지` · `초등 활동지` · `학급경영 자료` · `방과후 교안` · `한국어 교안` · `일본어 문법 정리` · `중국어 독학` · `영어 문법 정리` · `이미지 연상 영단어` · `상담 일지 양식` · `심리검사 해석` · `사회복지 실습일지` · `학교상담 자료` · `집단상담 프로그램` · `성교육 자료` · `PT 일지 양식` · `트레이너 해부학` · `태권도 지도법` · `배구 훈련 프로그램` · `육상 훈련 프로그램` · `코어운동 자료` · `스트레칭 지도` · `요가 시퀀스` · `필라테스 시퀀스` · `헤어 커트 이론` · `피부관리 고객차트` · `간호 진단` · `수술실 간호` · `중환자실 간호` · `의학용어 정리` · `초등 수학 활동지` · `한글떼기 활동지` · `받아쓰기 자료` · `독서 활동지` · `영어 파닉스 자료` · `생기부 문구 예시` · `학부모 상담 자료` · `영어회화 스크립트` · `일본어 회화 패턴` · `중국어 회화 패턴` · `스페인어 독학`
- *vecino* (50): `상담심리사 시험` · `임상심리사 기출` · `청소년상담사 기출` · `직업상담사 기출` · `생활스포츠지도사 기출` · `건강운동관리사 기출` · `피부관리사 필기` · `네일 필기 기출` · `메이크업 필기 기출` · `미용사 필기` · `물리치료사 국시` · `작업치료사 국시` · `방사선사 국시` · `임상병리사 국시` · `치위생사 국시` · `영양사 국시` · `응급구조사 국시` · `언어재활사 기출` · `한국어교육능력 검정시험` · `전기기능사 필기` · `전기산업기사 기출` · `소방설비기사 기출` · `산업안전기사 기출` · `건축기사 필기` · `위험물기능사 기출` · `전산회계 1급` · `재경관리사 기출` · `신용분석사 기출` · `투자자산운용사 기출` · `주택관리사 기출` · `사회조사분석사 2급` · `JLPT N2 기출` · `HSK 4급` · `토익 문법` · `사회복지사 1급 요약` · `간호사 국시 요약` · `한의사 국시` · `약사 국시` · `산업안전산업기사 기출` · `가스기능사 필기` · `에너지관리기능사 필기` · `조경기능사 필기` · `전산세무 2급` · `FAT 1급` · `TESAT 기출` · `경비지도사 기출` · `손해평가사 기출` · `JLPT N1 기출` · `OPIc 스크립트` · `토익스피킹 스크립트`

> Con las tres tandas, Asia tiene unas **285 de exploración** (unas 7 semanas a 6 por corrida) y **200 vecino**. Para
> mirar en las primeras corridas: los exámenes de JP, TW y KR pueden traer solo grandes academias (スタディング, 志光, 해커스);
> `FAT 1급` puede chocar con anuncios de dieta; `萬聖節 教案` ya pasó de fecha.

### Tanda 🟣 de Asia (2026-12-03) — nichos excluidos en occidente, solo para ASIA

Pedido de Carlos: «que no los descarte. Analicemos para ver si venden». En 🇯🇵 🇹🇼 🇰🇷 los cuatro nichos excluidos de
occidente se cazan (`CEREBRO.md` §0). Base: Northpage pasa la vara en 🇯🇵 con actividades para cuidadores de adultos mayores
(30 / 32) y funciones ejecutivas para profesionales de 療育 (20 / 31): **el público que compra es el profesional**, así que
primero van las de material de trabajo. Revisadas por revisor-traducciones (de 101 quedaron 60, 21 corregidas, 20 sacadas,
más sus propuestas). **Sacadas, no volver a cargarlas:** las que no llevan entregable (`活動` solo, `作り方`, `教學`, `만들기`,
`体操`: traen kits, talleres, centros y empleo; en 🇹🇼 `活動` además es «promoción»), las de electrodomésticos (`氣炸鍋`,
`에어프라이어`), las de puesto o servicio (`照顧服務員`, `日照中心`, `遊戲治療`, `感覺統合 遊戲`, `감각통합 놀이`) y las de crianza
sin entregable (`ADHD 子ども 接し方`, `ADHD 孩子 教養`, `ADHD 아이 훈육`). Una oferta que pase lleva 🟣 en la tarjeta.

**Japonés (ASIA: JP) — Tanda 🟣**
- *adulto mayor*: `高齢者 レク` · `介護 レクリエーション` · `高齢者 脳トレ プリント` · `デイサービス レク` · `介護 レク ネタ` · `認知症予防 プリント` · `高齢者 塗り絵` · `高齢者 脳トレ クイズ` · `介護 レク 素材`
- *neurokids*: `療育 教材` · `発達障害 教材` · `療育 プリント` · `ビジョントレーニング プリント` · `SST 教材` · `放デイ 教材` · `感覚統合 遊び` · `自閉症 絵カード` · `療育 手作り教材` · `発達支援 教材`
- *recetarios*: `レシピ PDF` · `離乳食 献立表` · `作り置き レシピ集` · `糖質制限 レシピ集` · `腸活 レシピ集` · `1週間 献立表` · `ダイエット レシピ集` · `介護食 レシピ` · `幼児食 レシピ` · `献立表 テンプレート` · `レシピ 電子書籍`
- *manualidades*: `かぎ針編み 編み図` · `棒針編み 編み図` · `刺繍 図案` · `ハンドメイド 型紙` · `洋服 型紙` · `パッチワーク 型紙` · `ビーズ レシピ` · `型紙 ダウンロード` · `あみぐるみ 編み図`

**Chino tradicional (ASIA: TW) — Tanda 🟣**
- *adulto mayor*: `長照 活動設計` · `預防失智 活動` · `懷舊治療 活動` · `長輩 認知訓練` · `長照 教案` · `延緩失能 教案`
- *neurokids*: `早療 教材` · `情緒 圖卡` · `注意力 訓練 學習單` · `社交技巧 教材` · `特教 教材` · `特教 學習單` · `早療 圖卡`
- *recetarios*: `食譜 電子書` · `副食品 食譜` · `減脂 食譜` · `便當 食譜` · `低醣 食譜` · `備餐 食譜` · `烘焙 食譜` · `減醣 食譜` · `一週 菜單`
- *manualidades*: `鉤針 織圖` · `棒針 織圖` · `刺繡 圖案` · `手作 紙型` · `洋裁 紙型` · `拼布 紙型` · `串珠 圖解` · `電子紙型` · `刺繡 圖稿`

**Coreano (ASIA: KR) — Tanda 🟣**
- *adulto mayor*: `어르신 활동지` · `노인 인지활동` · `치매예방 활동지` · `주간보호 프로그램 자료` · `회상요법 자료` · `노인 레크리에이션 자료` · `노인 미술활동` · `어르신 색칠도안` · `인지활동 자료`
- *neurokids*: `발달장애 활동지` · `특수교육 자료` · `언어치료 자료` · `사회성 훈련 자료` · `자폐 그림카드` · `느린학습자 자료` · `언어치료 활동지` · `특수교육 활동지`
- *recetarios*: `레시피 전자책` · `이유식 식단표` · `다이어트 식단표` · `저탄고지 레시피` · `도시락 레시피` · `밀프렙 레시피` · `베이킹 레시피` · `일주일 식단표`
- *manualidades*: `코바늘 도안` · `대바늘 도안` · `자수 도안` · `옷만들기 패턴` · `퀼트 도안` · `비즈공예 도안` · `뜨개질 도안` · `PDF 패턴`

> 105 keywords (JP 39 · TW 31 · KR 35). Para mirar en las primeras corridas: `レシピ PDF` puede traer regalos por registro en
> LINE (→ `[gate: LINE]`); `鉤針 織圖` y `棒針 織圖` quedaron con «confirmar» del revisor; `特教 資料` y `특수교육 자료` pueden traer
> preparación de oposiciones docentes. El ruido anticipado no está comprobado en la Biblioteca.
