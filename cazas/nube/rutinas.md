# Rutinas de la nube

Entorno: `env_01HHJfWCw4kCngd7cw3uj5Lq` (Default). Creadas el 2026-11-20. Conectores adjuntos: Meta_Ads_Library, Firecrawl, Claude_Docs, Claude_Code_Remote.

**Desde el 2026-11-22: una sola corrida por día**, de madrugada, una sesión cada 30 minutos (cada corrida dura
10-15 minutos, así no se pisan). Antes eran dos (mañana y tarde).

| Sesión | Id de la rutina | Cron (zona `Europe/Madrid`) | Hora local | Modelo |
|---|---|---|---|---|
| ASIA (JP, TW, KR) | `trig_0176UXG94z72UBCKQCCwTuXS` | `30 0 * * *` | 00:30 | claude-sonnet-5-5 |
| ESTE (RO, PL, CZ, HU) | `trig_01BoJZKpXC27ThoBVTDXipJM` | `0 1 * * *` | 01:00 | claude-sonnet-5-5 |
| EU (IT, FR, DE, PT, AT, CH, NL, BE) | `trig_019k6LjHpK6CZdz7WPeVaDka` | `30 1 * * *` | 01:30 | claude-sonnet-5-5 |
| BR | `trig_01VXzvyaBRKuNk8SXU4et1Vs` | `0 2 * * *` | 02:00 | claude-sonnet-5-5 |
| EN (US, GB, CA, AU) | `trig_01RkprFnJjhTDUmuPA9NHoJo` | `30 2 * * *` | 02:30 | claude-sonnet-5-5 |
| ES (CO, MX, ES, CL, PE) | `trig_01LiEvqkcztqFh7GXYYUykL9` | `0 3 * * *` | 03:00 | claude-sonnet-5-5 |

| RECONTEOS (agenda vencida) | *pendiente de crear* | `15 7 * * 0` | domingos 07:15 | claude-sonnet-5-5 |
| FÁBRICA de keywords (§5 de semillas) | *pendiente de crear* | `0 10 * * 6` | sábados 10:00 | claude-sonnet-5-5 (revisor en Opus) |

> RECONTEOS y FÁBRICA, pedidas por Carlos el 2026-12-03; prompts en `prompts/reconteos.md` y `prompts/fabrica.md`.
> Van en la misma cuenta que las cazas. El prompt de cada rutina es: «Leé `cazas/nube/prompts/<reconteos|fabrica>.md`
> del repo y seguilo al pie de la letra.» Conectores: Meta_Ads_Library y Firecrawl.

> **Horario del 2026-12-26 (pedido de Carlos):** ASIA a las 00:30 y las demás cada 30 minutos, de este a oeste.

> Tabla corregida el 2026-12-01 con los cron reales de la API (desde el 23/24-nov usan `CRON_TZ=Europe/Madrid`, así que
> no cambian con el horario de verano). ASIA sumada por Carlos el mismo día, a las 06:30.


> CL y PE (en ES) y AT, CH, NL y BE (en EU) sumados por Carlos el 2026-11-21. Cada keyword se busca solo en los países de su idioma.
