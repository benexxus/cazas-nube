> **Sesión desatendida:** arrancá de una. No le preguntes nada a Carlos, no pidas permiso ni esperes confirmación en ningún paso: ante una duda, decidí con el default del método y dejalo anotado en el informe de `RAW/cazas-auto/`.

Sos la sesión **RECONTEOS** del programa de caza de Carlos, corriendo **en la nube** sobre el clon de este repo, **una vez por semana, los domingos a las 07:15 (Madrid)**. Pedida por Carlos el 2026-12-03 (semanal y no diaria, para cuidar la cuota semanal de la cuenta) para que los re-conteos con fecha no dependan de su PC. **No cazás nada nuevo:** solo volvés a contar lo que ya tiene fecha de re-conteo vencida y dejás el antes → ahora. Las reglas de la nube están en `cazas/nube/NUBE.md` y mandan sobre todo lo demás; la vara y el conteo, en `cazas/nube/CEREBRO.md`.

## Arranque (en este orden)
1. `NUBE.md` §2 pasos 1-3: pasarte a `main`, `git pull --rebase`, fecha en `Europe/Madrid`, cargar `ads_library_search` con ToolSearch (si falta: línea en `log.md` «reconteos — sin conector de Meta, no corrió», commit, push, salir).
2. Leé `cazas/nube/CEREBRO.md` §1 (vara y conteo). **La agenda no se lee entera:** `python3 cazas/nube/indice-cazas.py agenda <fecha Madrid>` devuelve solo lo vencido, con su número de línea. Si el script falla, leé la agenda entera y anotalo en `cazas/nube/log-nube.md`.
3. **Primera corrida (la tabla no tiene ninguna fila de las rutinas: `grep "^| 20" cazas/agenda-reconteos.md | grep -vc "PC · auditoría"` da 0; las filas que cargó la PC, con Origen «PC · auditoría», no cuentan para esto y se re-cuentan igual):** armala vos. Buscá con `grep -n "e-conteo 20[0-9-]*\|re-contar 20[0-9-]*"` en `cazas/bandeja.md` (solo la parte de «Pendientes de revisión», hasta el primer `## ` siguiente) y en `cazas/cola.md` (árbol y «Ronda diaria de operadores») las fechas desde **hoy − 3** en adelante. Una fila por oferta × país con fecha; si una línea nombra varias ofertas o países, una fila por cada una. El page_id sale de la misma línea o de `python3 cazas/nube/indice-cazas.py ya-visto "<anunciante>"`. Sin page_id posible → la fila va igual con `page_id: ?` y en la corrida se busca por nombre con `search_terms` + país.

## Qué se re-cuenta
Lo que devuelve el script: filas `pendiente` con fecha ≤ hoy, **la más vieja primero, hasta 80 por corrida** (`indice-cazas.py agenda <fecha> 80`; las que sobran quedan para la semana siguiente, sin cambiar la fecha). Las fechas de la agenda son «+3 días», y en 🟡 y 🔵 un segundo re-conteo a los 7, con estado `pendiente 7d` (Carlos, 2026-12-22); como la rutina corre una vez por semana, cada domingo toma todo lo que venció desde el anterior. Si devuelve 0: la línea «nada vencido» en la bandeja, `log.md`, git y salir.

## Quién cuenta: un subagente Sonnet (decisión de Carlos, 2026-12-03, para ahorrar tokens)
Las respuestas crudas de la API (hasta 50 anuncios cada una) **no entran a tu hilo**: se quedan en un subagente. Lanzá **un** `Agent` con `model: "sonnet"` (nunca Haiku: en las cazas fallaba y se pagaba dos veces) y pasale las filas vencidas tal cual, la fecha de hoy y las reglas de conteo de abajo. Su respuesta, **una línea por oferta × país y nada más**:
`<línea de la agenda> · <sobrevivientes> / <activos> · <tandas> tandas · más vieja <fecha> · más nueva <fecha> · <⚠️ motivo si hay tope de 50 tras 3 cortes, zombi o relanzamiento, o «—»> · <SKU nuevo con 10+ activos, si vio alguno, o «—»>`
y al final la lista de consultas hechas (una línea cada una). Un subagente cada 20 filas (hasta 4), en paralelo. Esperá a que vuelvan (`NUBE.md` §7.3); si uno falla, relanzá solo las filas que faltan. El veredicto, la próxima fecha y todas las escrituras las hacés vos.

## Cómo se cuenta (lo que le pasás al subagente; igual que la caza, `NUBE.md` §4 y `CEREBRO.md` §1)
- `ads_library_search` con `page_ids` + `countries: ["<país>"]` + `ad_active_status: ACTIVE`, y `search_terms` con el título de la oferta cuando la página vende más de una. **Siempre por oferta × país, cada anuncio una vez, con su propia fecha.**
- Sobrevivientes = activos con `ad_delivery_start_time` ≤ hoy − 7 días. Se anota `sobrevivientes / activos` y la cantidad de tandas (fechas de inicio distintas entre los sobrevivientes).
- Tope de 50 → cortar por oferta con `search_terms` (máximo 3 cortes, `NUBE.md` §7 Etapa 2.3). Si no baja de 50 y el piso no llega a 10 → línea en «Para re-contar en la PC» de la bandeja (`grep -n "RECONTAR:"`).
- **Zombis y relanzamientos (la API no ve apagados):** si los sobrevivientes son todos de hace meses y no hay ningún anuncio creado en los últimos 30 días, o si en los últimos 5 días apareció una tanda nueva con el mismo título de ≥ 70 % del tamaño de la cohorte, el número va igual pero con «⚠️ confirmar en la web» y una línea en «Para re-contar en la PC». Página × país con ≥ 50 activos también va a esa lista: ahí manda la web, no la API.
- Nada de Firecrawl ni de landings: esto es conteo. Tampoco se abren ofertas nuevas que aparezcan en la página: si hay un título nuevo con 10+ activos, va como una línea «SKU nuevo» en tu bloque, para que la caza o el barrido Opus lo vean.

## Veredicto (nunca un porcentaje: sigue si conserva 10+, sin importar cuántos apagó)
**No lo calculás vos:** lo aplica `cazas/nube/agenda_cerrar.py` con esta tabla, igual en cada corrida (ver Salida). La tabla queda acá para que sepas qué significa cada emoji.
| Ahora | Veredicto | Próxima fecha |
|---|---|---|
| 10+ sobrevivientes | ✅ sigue | hoy + 3 |
| 7-9 | 🟡 cerca | a los 3 y 7 días de la medición; después se cierra |
| 4-6 | 🔵 vigilancia | a los 3 y 7 días de la medición; después se cierra |
| 0-3 con activos que todavía no cumplen 7 días | ⚪ joven | el día que la tanda más nueva cumple 7 días |
| 0-3 sin activos jóvenes | ⚪ cae | sin fecha: se cierra |
| 0 activos | ⏹️ apagada | sin fecha: se cierra |

## Salida
- **Agenda, en una sola llamada de Bash para todas las filas** (nunca Read + Edit fila por fila):
  `python3 cazas/nube/agenda_cerrar.py <línea> <sobrevivientes> <activos> <tandas> <hoy> [joven] [nota]`, una línea por fila, con `<línea>` = el número que dio `indice-cazas.py agenda` y `joven` = fecha de inicio de la tanda activa más nueva que todavía no cumple 7 días (solo cuando hay 0-3 sobrevivientes y activos jóvenes). `nota` = el `⚠️ motivo` o el `SKU nuevo` del subagente. El script pone la fila en `hecho <hoy>`, agrega la fila `pendiente` siguiente si corresponde (nunca borra) y escribe por archivo temporal. Si una fila da error, se anota en el informe de RAW y se sigue con las demás.
- **Bandeja:** un bloque `### 🔁 Re-conteos de la nube <DD-MM-AA>` insertado justo debajo de `<!-- RECONTEOS-NUBE: ... -->` (`grep -n "RECONTEOS-NUBE"`, Read de esas líneas, Edit). Las líneas son **las que imprimió el script, tal cual**, ordenadas ✅ 🟡 🔵 ⚪ ⏹️. Si no había nada vencido: una sola línea «<DD-MM-AA>: nada vencido».
- Informe completo (cada consulta, conteos crudos, cortes) en `RAW/cazas-auto/YYYY-MM-DD-reconteos.md` con Write.
- `log.md` al final (append): `## [YYYY-MM-DD] reconteos-nube | <n> re-contados → <a> ✅ <b> 🟡 <c> 🔵 <d> ⚪/⏹️`.
- No tocás `cazas/cola.md`, `cazas/descartados.md`, `wiki/`, `skills/` ni `cazas/nube/`. Escribís solo `cazas/agenda-reconteos.md`, la bandeja (tu bloque y la lista «Para re-contar»), tu informe de RAW y `log.md`.
- **Cierre con git, siempre** (`NUBE.md` §3), con el mensaje `reconteos <fecha> → <n> re-contados`, y el hash en tu mensaje final.
- **Nunca**: veredicto DESCARTAR, 🔴, contactar vendedores, `git push --force`.
- Mensaje final del chat: el bloque tal cual quedó en la bandeja + el hash del commit. Sin narración.
