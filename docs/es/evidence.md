# Evidencia y límites

[Inicio](index.md) · [English](../en/evidence.md)

Fecha de corte: **2026-11-27**. Resumen curado de notas operativas y pruebas del proyecto de origen. No es una auditoría independiente ni un nuevo inventario en vivo. No se publican logs brutos ni identificadores del servidor.

| Fecha | Resultado documentado | Alcance y límite |
| --- | --- | --- |
| 2026-10-11 | Configuración de seguridad, firewall y servicios iniciales comprobada. | Aplicación repetida, denegaciones en red virtual y acceso LAN; reinicio completo pendiente. |
| 2026-11-02 | Recuperación tras cambio de red: SSH nuevo, DNS UDP/TCP, bloqueo DNS y HTTP desde el PC. | Una regla añadida detrás de un descarte falló; reconstrucción de la cadena comprobada dos veces sin duplicados. No demuestra acceso móvil. |
| 2026-11-21 | Wiki: respuestas autenticadas y rechazo sin credenciales desde LAN. | Escucha VPN respondió desde el servidor; PC agotó el tiempo. HTTP LAN no cifra credenciales. |
| 2026-11-22 | Primer despliegue de HappyMeal por Actions documentado, ejecución 7. | Hecho registrado en la guía de despliegue; no repetido para crear este portfolio. |
| 2026-11-23 | Restauración en una base separada comunicada y documentada. | No equivale a recuperación completa tras pérdida del servidor o migración incompatible. |
| 2026-11-23 | Retención máxima de tres copias probada con scripts aislados. | El listado real revisado tenía una copia. No afirmar tres copias reales. |
| 2026-11-27 | 15 pruebas MCP con Docker/Caddy simulados sobre Debian. | Validan lógica y protocolo; no despliegue real de nuevas apps ni HTTPS público. |
| 2026-11-27 | Instalación MCP: broker/sudo/stdio reales para dos identidades. | Resultados iniciales comunicados por el propietario; después se comprobaron cuentas, permisos y salud LAN de la API. |
| 2026-11-27 | Ambas identidades SSH, negociación MCP, diez herramientas, consultas y rechazos por LAN. Cliente Codex CLI probado. | Claves privadas cifradas permanecen en el PC. Claude Code no estaba disponible: cliente no probado. No había apps MCP gestionadas. |
| 2026-11-27 | Wiki operativa publicada tras compilar y comprobar enlaces. | Publicación por LAN; el acceso SSH externo desde el PC agotó el tiempo. |

## Verificación de esta edición

Consultar [validación](validation.md) para comandos, resultados y alcance de las comprobaciones del snapshot público. Las pruebas adaptadas no heredan automáticamente el estado de instalación del sistema de origen. La CI incluida ejecuta las mismas comprobaciones en un runner Linux cuando se publica; tener un workflow no demuestra que haya pasado en GitHub.

## Pendiente

Cliente Claude Code; acceso exterior actual; despliegue nuevo por MCP y recuperación con contenedores reales; DNS/TLS/proxy públicos; reinicio completo; copias fuera del equipo y recuperación completa del sistema. No se publican métricas de disponibilidad, cobertura o rendimiento porque no se midieron.
