# Validación de la edición pública

[Inicio](index.md) · [English](../en/validation.md)

Fecha: **2026-11-27**. Comprobaciones locales sobre esta edición en Windows, Python 3.12.14 y Node.js 24.22.3. No acreditan instalación ni conexión al servidor.

| Control | Resultado y alcance |
| --- | --- |
| `python -m unittest discover -s labs/bounded-mcp -v` | 15 pruebas correctas. Docker/Caddy simulados; proceso stdio con host temporal. |
| `python -m unittest discover -s labs/deployment -v` | 8 pruebas correctas. Orden, copia previa, retención sintética, fallos e interrupción en memoria. |
| `python -m unittest discover -s scripts -v` | 4 pruebas correctas del detector de publicación con fixtures sintéticos. |
| `python labs/deployment/state_machine.py` | Muestra `healthy` y `needs-recovery` con el bloqueo esperado. |
| `pnpm install --frozen-lockfile` | Dependencias instaladas desde lockfile propio con pnpm 11.25.0. |
| `pnpm docs:build` | VitePress 1.6.4 compilado; enlaces muertos corregidos antes de publicar. |
| `python scripts/check.py` | Archivos públicos, páginas equivalentes, enlaces locales y patrones sensibles correctos. |
| `python scripts/check.py --history` | Control obligatorio sobre los commits finales antes de publicar. |

También se revisa el contenido contra identificadores de las fuentes privadas, sin publicarlos. El historial es nuevo y no incluye backups, claves, inventario real ni recursos personales. Los detectores son heurísticos; no constituyen una garantía universal de ausencia de secretos.

El workflow reproduce los controles con Python 3.12 y Node.js 22 en Linux. Su resultado remoto se comprueba después del push; esta tabla registra ejecuciones locales, no una ejecución GitHub anticipada. Consulta [aprendizaje](learning.md) para repetir los comandos.
