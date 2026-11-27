# Arquitectura y fronteras

[Inicio](index.md) · [English](../en/architecture.md)

## Sistema de origen

Debian 13 ejecuta Docker Compose y unidades systemd. Pi-hole ofrece DNS; un firewall propio conserva las reglas de Docker y delimita entrada al host y tráfico hacia contenedores. Tailscale aporta una red privada; no sustituye los permisos del firewall. La wiki VitePress tiene autenticación y un publicador estático restringido.

| Frontera | Permiso y responsabilidad |
| --- | --- |
| Administrador | Prepara política root, cuentas, firewall, DNS y recuperación. |
| Actions → SSH restringido | Solicita un commit y número de ejecución; no obtiene shell ni acceso genérico a Docker. |
| Broker de despliegue → API/PostgreSQL | Serializa, copia antes de migrar, comprueba salud y bloquea tras un fallo que requiere revisión. |
| Agente → MCP por stdio sobre SSH | Identidad independiente, conjunto permitido de herramientas y prefijo de apps. |
| Broker MCP → Docker/proxy | Plantilla fija, imágenes aprobadas por digest y nombres autorizados. El broker root forma parte de la frontera de confianza. |
| Publicador → wiki | Valida un archivo estático y cambia la versión; no concede administración de servicios. |

El grupo Docker equivale a privilegios amplios sobre el host. Las identidades restringidas no necesitan pertenecer a él. Los secretos permanecen en configuración administrativa fuera de los argumentos MCP y de este repositorio.

## Evolución que importa

- **2026-10-11:** se documentaron actualizaciones de seguridad, firewall, Pi-hole, VPN y wiki. Los paquetes de Docker y Tailscale necesitan mantenimiento separado.
- **2026-10-14:** se añadió un escape room personal; tuvo acceso exterior temporal. El juego y sus datos no forman parte de esta edición.
- **2026-11-02:** un cambio de red dejó direcciones antiguas en servicios y reglas. Añadir una nueva subred después de un descarte no reparó DNS: hubo que reconstruir la cadena afectada y repetir pruebas LAN.
- **2026-11-21:** la wiki recibió una escucha LAN autenticada separada. El propietario confirmó la retirada de Glossary.
- **2026-11-22/23:** se documentaron el primer despliegue de HappyMeal por Actions y una restauración en base temporal. La API ocupa un puerto que antes se atribuía al juego; los diagramas antiguos no son inventario vigente.
- **2026-11-27:** MCP instalado y consultas por LAN comprobadas; nuevas apps y publicación web aún no verificadas.

## Laboratorios públicos

`labs/bounded-mcp/` conserva el control de permisos y la lógica del broker, adaptados a nombres y rutas neutros. `ghcr.io/example/`, `demo.example.org` y los digests repetidos son fixtures; no identifican imágenes descargables. El endpoint fijo de la API del ejemplo usa loopback `18080`; no describe el puerto real.

`labs/deployment/` es un modelo nuevo en memoria de las reglas del despliegue. No ejecuta migraciones, backups, SSH ni Docker. Sirve para razonar sobre fallos, no para instalar la automatización original.

No hay inventario vivo ni mapa de acceso a Internet en esta edición. [Evidencia y límites](evidence.md).
