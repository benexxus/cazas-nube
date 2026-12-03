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
- Meta: **~30 keywords nuevas por idioma antes del revisor**, de las fuentes de la skill, en su orden. Trends **sembrado con un tema o molde concreto**, últimos 3 meses; **tope de 20 consultas a Trends por corrida** (≈ 100 créditos de Firecrawl). En ASIA, el foco es el material de trabajo para profesionales (`semillas.md` §5, Tanda 3) y la «Tanda 🟣» solo para ASIA.
- **Filtro de potencial, 3 de 5**, y la lista de lo que no pasa, tal cual están en la skill.
- **Local, no escala (Carlos, 2026-12-02):** nada cuyo contenido dependa de la ley, los impuestos, los trámites o un examen de **un solo país**. Las «vecino» (exámenes y concursos con fecha) solo si el examen existe en varios países o es una certificación internacional; si no, no entra.
- **Adaptado al país no es local (Carlos, 2026-12-03):** si el mismo formato se vende igual en otros mercados y solo cambia la parte legal (guías por cantón o estado, modelos de testamento del país), **clasifica**. Caso: Le Classeur Si Demain 🇨🇭 (Equilia, 183 / 224), el mismo molde que los kits de herencia y papeles de 🇬🇧 y 🇦🇺. Local es solo lo que no tiene equivalente afuera: un examen, una reforma o un trámite de un solo país.
- Nichos excluidos fuera de ASIA: neurokids, recetarios, actividades para adulto mayor, manualidades. No se generan keywords de esos nichos salvo para la «Tanda 🟣» de ASIA.
- **Repetidos, por script:** escribí las candidatas en un archivo temporal (una por línea, fuera del repo) y corré `python3 cazas/nube/stock_fabrica.py dup < /tmp/candidatas.txt`. Busca en `semillas.md`, `semillas-usadas.md`, `cola.md`, `bandeja.md`, `descartados.md` y `RAW/cazas-auto/`. Toda `REPETIDA` sale; solo siguen las `NUEVA`.
- Para el formato del bloque nuevo no leas §5 entero: `grep -n "^\*\*<Idioma> (" cazas/nube/semillas.md` y Read de esas líneas con offset.
- **Prueba de humo, opcional y barata:** si dudás de una keyword, una sola consulta `ads_library_search` en el país principal del idioma, `limit: 10`. Si trae solo academias, apps, servicios locales o ruido (mini-dramas en Asia), sale. Máximo 15 consultas en toda la corrida.

## 3. Revisión nativa (obligatoria)
- La nube no tiene los agentes de la PC: el revisor vive en `cazas/nube/agentes/revisor-traducciones.md`. Lanzá **un subagente `Agent` por idioma** con `model: "opus"`, cuyo prompt sea **el cuerpo entero de ese archivo** (sin el encabezado `---`) seguido del brief: idioma y mercado, «keywords para buscar anuncios de infoproductos en la Biblioteca de anuncios de Meta, no copy», la lista con su marca exploración / vecino, y la pregunta: «¿cada una es la forma natural en que un nativo buscaría eso, y trae el producto digital o trae academias, cursos presenciales, servicios, apps, contenido gratis o captación por mensaje?». Que devuelva la tabla con corrección o «sacar».
- Esperá a todos los subagentes antes de escribir (si alguno queda pendiente, esperalo como dice `NUBE.md` §7.3). Aplicá sus correcciones; lo que marca «sacar», sale.

## 4. Salida
- **`cazas/nube/semillas.md` §5:** al final de la sección de cada idioma, un bloque nuevo `- *exploración* (<n>, fábrica nube <DD-MM-AA>): ...` y, si hay, `- *vecino* (<n>, fábrica nube <DD-MM-AA>): ...`, con el mismo formato de las tandas de arriba (keywords entre backticks, separadas por ` · `). **Es la única excepción a «nunca tocar `cazas/nube/`»: solo §5 de `semillas.md`, solo agregando con Edit, nunca reescribiendo ni moviendo keywords existentes.**
- Informe completo en `RAW/cazas-auto/YYYY-MM-DD-fabrica.md` con Write: stock por idioma antes y después, consultas a Trends con su semilla y lo que trajeron, keywords descartadas por el filtro y por el revisor con su motivo, créditos de Firecrawl usados.
- `log.md` al final (append): `## [YYYY-MM-DD] fabrica-nube | <idiomas> → <n> keywords nuevas (<m> sacadas por el revisor, <k> consultas a Trends)`.
- **Cierre con git, siempre** (`NUBE.md` §3), con el mensaje `fabrica <fecha> <idiomas> → <n> keywords`, y el hash en tu mensaje final.
- Nunca: tocar otra parte de `cazas/nube/`, `skills/`, `CLAUDE.md`, la bandeja o la cola; `git push --force`.
- Mensaje final del chat: una línea por idioma (`<idioma>: <antes> → <después> nunca usadas, +<n>`) + el hash del commit. Sin narración.
