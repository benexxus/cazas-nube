# Semillas — de dónde salen los nichos que todavía no miramos

Generador de nichos nuevos para las rutinas (pedido de Carlos, 2026-11-21). La cola se estaba quedando
sin nodos `virgen` porque el modo A repetía siempre las mismas 13-14 huellas. Este archivo es el
combustible: **las rutinas lo leen, no lo editan** (vive en `cazas/nube/`). Lo que van usando se anota
en `cazas/semillas-usadas.md`, para no repetir.

## 0. Cómo se usa (cada corrida, en la Etapa 1 de `NUBE.md` §7)

1. **Las keywords que ya trajeron productos están en la lista única** (`cazas/nube/keywords-ganadoras.csv`, la misma de la PC) y salen de
   `python3 skills/cazar/scripts/ganadoras.py lista <ZONA>`: vuelven a los 15 días. Las que no trajeron nada se eliminaron el 2026-12-25 por pedido de
   Carlos y no se buscan más. **Este archivo es la materia prima para armar combinaciones nuevas**, y cada una pasa antes por
   `python3 skills/cazar/scripts/ganadoras.py dup`: solo se busca si sale `NUEVA`.
2. Alimenta el **motor 5** (exploración: 8 de la lista única · 2 molde × tema, §2 × §3 · 2 momentos, §4) y los temas de los motores 1 y 2
   (§3-4). Si la lista única trae menos de 8, el resto sale de §5 si hay y, si no, de más combinaciones. En las sesiones de varios
   idiomas (EU, ESTE, ASIA), repartilas parejo. Un tema que ya es nodo en `cazas/cola.md` o cae en un molde que ya ganó no cuenta.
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
> 🟣 **Salvo en ASIA** (Carlos, 2026-12-03): en 🇯🇵 🇹🇼 🇰🇷 se cazan.

## 1. Huellas de formato, por idioma

Pasaron a la lista única las que trajeron productos; el resto se eliminó el 2026-12-25. Se piden con `python3 skills/cazar/scripts/ganadoras.py lista <ZONA>`.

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

## 5. Fábrica de keywords: solo las nuevas, sin probar

Vacía desde el 2026-12-25: todas las tandas se probaron. Las que trajeron productos están en la lista única. Acá entran solo keywords
**nuevas**, armadas con las reglas de `CEREBRO.md` §10 y pasadas por `dup`. «Exploración» = motor 5; «vecino» = motor 2.

**Inglés (EN: US, GB, CA, AU)**
- *exploración* (0):

**Portugués (BR y PT; las marcadas 🇵🇹 solo en Portugal)**
- *exploración* (0):

**Español (ES: CO, MX, ES, CL, PE)**
- *exploración* (0):

**Francés (EU: FR, BE, CH)**
- *exploración* (0):

**Italiano (EU: IT, CH)**
- *exploración* (0):

**Alemán (EU: DE, AT, CH)**
- *exploración* (0):

**Neerlandés (EU: NL, BE)**
- *exploración* (0):

**Rumano (ESTE: RO)**
- *exploración* (0):

**Polaco (ESTE: PL)**
- *exploración* (0):

**Checo (ESTE: CZ)**
- *exploración* (0):

**Húngaro (ESTE: HU)**
- *exploración* (0):

**Japonés (ASIA: JP)**
- *exploración* (0):

**Chino tradicional (ASIA: TW)**
- *exploración* (0):

**Coreano (ASIA: KR)**
- *exploración* (0):
