> **Sesión desatendida:** arrancá de una. No le preguntes nada a Carlos, no pidas permiso ni esperes confirmación en ningún paso: ante una duda, decidí con el default del método y dejalo anotado en el informe de `RAW/cazas-auto/`.

Sos la sesión **FÁBRICA** del programa de caza de Carlos, corriendo **en la nube** sobre el clon de este repo, una vez por semana (sábado 10:00 Madrid). Pedida por Carlos el 2026-12-03 para que las cazas nunca se queden sin keywords de exploración. **No cazás:** reponés la lista de `cazas/nube/semillas.md` §5 en los idiomas que se están quedando sin stock. El método es el de la PC: `skills/cazar/SKILL.md` §«🏭 Fábrica de keywords», que se cumple al pie de la letra con las adaptaciones de abajo.

## Arranque (en este orden)
1. `NUBE.md` §2 pasos 1-2: pasarte a `main`, `git pull --rebase`, fecha en `Europe/Madrid`.
2. Leé `skills/cazar/SKILL.md` §«🏭 Fábrica de keywords» y `cazas/nube/CEREBRO.md` §0 (gate, nichos excluidos, «local, no escala»). **`semillas.md` §5, la cola y los usados no se leen enteros** (pesan ~170 KB): el stock y los repetidos salen de `python3 cazas/nube/stock_fabrica.py` (§1 y §2). Si el script falla, volvé a la lectura completa y anotalo en `cazas/nube/log-nube.md`.
3. Cargá con ToolSearch la herramienta de Google Trends de Firecrawl (`trends` / `related_queries`) y `ads_library_search`. Si Trends no aparece, la tanda se hace igual con las otras fuentes (así se hizo la tanda 1 de Asia) y lo anotás en `cazas/nube/log-nube.md`.

## 1. Qué idiomas se reponen
- Los 14 idiomas con lista en §5: inglés · portugués · español · italiano · francés · alemán · neerlandés · rumano · polaco · checo · húngaro · japonés · chino tradicional · coreano.
- `python3 cazas/nube/stock_fabrica.py 20 3` cuenta, por idioma, las keywords **«exploración» nunca usadas** (usada = aparece en `cazas/semillas-usadas.md`, `cazas/cola.md` o `RAW/cazas-auto/`) y devuelve la línea `REPONER:`.
- Se reponen **los idiomas de esa línea** (los 3 con menos stock, solo si tienen **menos de 20** nunca usadas). Si dice `REPONER: nada`: una línea en `log.md` («fábrica <fecha>: stock suficiente, <idioma más bajo> con <n>»), commit, push y salir. No se fabrica por fabricar.

## 2. La tanda (por idioma elegido)

### Cómo se arma cada keyword (Carlos, 2026-12-25: «Sí, pasalas»; mandan sobre lo que las contradiga más abajo)
Salen de 5.244 búsquedas de la PC.
- **Palabra de formato nativa, sola o con un tema** (`quick reference`, `<tema> illustrated`). Trajeron una página con 10+ anuncios de 7+ días: formato 23 de cada 100 búsquedas · exploración 7 · tema vecino 5 · banco traducido 3. No todas las de la tanda son de formato: la exploración sigue siendo territorio nuevo.
- **2 o 3 palabras, nunca 4.** Es obligatoria, no una de las 5 del filtro. En japonés, chino y coreano, 2 o 3 términos separados por espacio.
- **Se copia de los anuncios vivos, nunca se traduce ni se arma por combinación.** Primera fuente: cómo nombran el formato los anuncios de las ofertas que pasaron la vara (`python3 cazas/nube/indice-cazas.py bandeja` y, por `page_ids`, sus textos). Armadas por combinación, `<tema> illustrated guide / handbook` dieron 5 de 95.
- **Se cuentan operadores distintos, no aciertos:** 260 keywords que sirvieron llevaban a 83 páginas. Si varias de la tanda traen siempre las mismas páginas, queda una y las otras se cambian.
- **Inglés primero** si está en la línea `REPONER:`. No cambia qué idiomas se reponen ni el reparto de las cazas diarias.
- **Marca:** formato solo o con tema nuevo → *exploración*; si cae en un molde que ya ganó (`CEREBRO.md` §9) → *vecino*.

### Prueba de 10 (obligatoria, antes de armar el resto)
1. Armá **10 por idioma** y sacá las repetidas con el script de abajo.
2. Buscá cada una con `ads_library_search`: un país (el principal del idioma), `ACTIVE`, `limit: 10`. **Trae anuncios** = al menos un anuncio activo de un infoproducto en ese idioma. Solo academias, apps, servicios, físicos o mini-dramas = no trae. La API muestra los más nuevos y no filtra por fecha: la prueba dice si hay anuncios, **no mide la vara**.
3. **5 o más traen anuncios** → armá el resto con el mismo molde. **Menos de 5** → cambiá el molde y probá otras 10, una sola vez. Si vuelve a dar menos de 5, ese idioma queda con las que trajeron anuncios y se anota en `cazas/nube/log-nube.md`.
4. **Registro:** la que dio **cero anuncios activos** sale y va a `cazas/semillas-usadas.md` (Edit al final, sesión `FÁBRICA`, `cero activo` en la columna de páginas); `python3 skills/cazar/scripts/ganadoras.py cerrar` la pasa a descartadas. Las que quedan en §5 **no se registran ahí ni se escriben en el informe**: `stock_fabrica.py` las contaría como usadas y ninguna caza las tomaría.

### Fuentes, filtro y repetidos
- Meta: **~30 keywords nuevas por idioma antes del revisor**, contando las 10 de la prueba, de las fuentes de la skill, en su orden. Trends **sembrado con un tema o molde concreto**, últimos 3 meses; **tope de 20 consultas a Trends por corrida** (≈ 100 créditos de Firecrawl). En ASIA, el foco es el material de trabajo para profesionales y los cuatro nichos 🟣 solo para ASIA.
- **Filtro de potencial, 3 de 5**, y la lista de lo que no pasa, tal cual están en la skill.
- **Local, no escala (Carlos, 2026-12-02):** nada cuyo contenido dependa de la ley, los impuestos, los trámites o un examen de **un solo país**. Las «vecino» (exámenes y concursos con fecha) solo si el examen existe en varios países o es una certificación internacional; si no, no entra.
- **Adaptado al país no es local (Carlos, 2026-12-03):** si el mismo formato se vende igual en otros mercados y solo cambia la parte legal (guías por cantón o estado, modelos de testamento del país), **clasifica**. Caso: Le Classeur Si Demain 🇨🇭 (Equilia, 183 / 224), el mismo molde que los kits de herencia y papeles de 🇬🇧 y 🇦🇺. Local es solo lo que no tiene equivalente afuera: un examen, una reforma o un trámite de un solo país.
- Nichos excluidos fuera de ASIA: neurokids, recetarios, actividades para adulto mayor, manualidades. No se generan keywords de esos nichos salvo para ASIA (🟣).
- **Repetidos, por script:** escribí las candidatas en un archivo temporal (una por línea, fuera del repo) y corré `python3 cazas/nube/stock_fabrica.py dup < /tmp/candidatas.txt`. Busca en `semillas.md`, `semillas-usadas.md`, `cola.md`, `bandeja.md`, `descartados.md` y `RAW/cazas-auto/`. Toda `REPETIDA` sale; solo siguen las `NUEVA`.
- Para el formato del bloque nuevo no leas §5 entero: `grep -n "^\*\*<Idioma> (" cazas/nube/semillas.md` y Read de esas líneas con offset.
- **Dudas del resto de la tanda:** misma consulta que en la prueba de 10, máximo 15 en toda la corrida, aparte de la prueba.

## 3. Revisión nativa (obligatoria)
- La nube no tiene los agentes de la PC: el revisor vive en `cazas/nube/agentes/revisor-traducciones.md`. Lanzá **un subagente `Agent` por idioma** con `model: "opus"`, cuyo prompt sea **el cuerpo entero de ese archivo** (sin el encabezado `---`) seguido del brief: idioma y mercado, «keywords para buscar anuncios de infoproductos en la Biblioteca de anuncios de Meta, no copy», la lista con su marca exploración / vecino, y la pregunta: «¿cada una es la forma natural en que un nativo buscaría eso, y trae el producto digital o trae academias, cursos presenciales, servicios, apps, contenido gratis o captación por mensaje?». Que devuelva la tabla con corrección o «sacar».
- Esperá a todos los subagentes antes de escribir (si alguno queda pendiente, esperalo como dice `NUBE.md` §7.3). Aplicá sus correcciones; lo que marca «sacar», sale. **Excepción (Carlos, 2026-12-25):** si la keyword trajo anuncios de infoproductos en la prueba de 10, manda el anuncio y queda.

## 4. Salida
- **`cazas/nube/semillas.md` §5:** al final de la sección de cada idioma, un bloque nuevo `- *exploración* (<n>, fábrica nube <DD-MM-AA>): ...` y, si hay, `- *vecino* (<n>, fábrica nube <DD-MM-AA>): ...`, con el mismo formato de las tandas de arriba (keywords entre backticks, separadas por ` · `). **Es la única excepción a «nunca tocar `cazas/nube/`», además de anotar en `log-nube.md`: solo §5 de `semillas.md`, solo agregando con Edit, nunca reescribiendo ni moviendo keywords existentes.**
- Informe completo en `RAW/cazas-auto/YYYY-MM-DD-fabrica.md` con Write (sin escribir las keywords que quedaron en §5, solo cuántas): stock por idioma antes y después, prueba de 10 por idioma (cuántas trajeron anuncios, cuántas páginas distintas y si hubo que cambiar el molde), consultas a Trends con su semilla y lo que trajeron, keywords descartadas por el filtro y por el revisor con su motivo, créditos de Firecrawl usados.
- `log.md` al final (append): `## [YYYY-MM-DD] fabrica-nube | <idiomas> → <n> keywords nuevas (<m> sacadas por el revisor, <k> consultas a Trends)`.
- **Cierre con git, siempre** (`NUBE.md` §3), con el mensaje `fabrica <fecha> <idiomas> → <n> keywords`, y el hash en tu mensaje final.
- Nunca: tocar otra parte de `cazas/nube/`, `skills/`, `CLAUDE.md`, la bandeja o la cola; `git push --force`.
- Mensaje final del chat: una línea por idioma (`<idioma>: <antes> → <después> nunca usadas, +<n>`) + el hash del commit. Sin narración.
