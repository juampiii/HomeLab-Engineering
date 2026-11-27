# HomeLab Engineering

**De un servidor doméstico a operaciones reproducibles: Linux, contenedores, despliegue y recuperación.**

[English](README.en.md) · [Arquitectura](docs/es/architecture.md) · [Evidencia y límites](docs/es/evidence.md) · [Aprender ejecutando](docs/es/learning.md)

Este portfolio presenta una edición pública del trabajo realizado en un homelab Debian 13. El proyecto combina Docker Compose, Pi-hole, firewall, Tailscale, una wiki bilingüe y despliegue de una API con GitHub Actions y GHCR. Incluye un broker MCP que limita qué puede hacer cada agente mediante identidades SSH independientes.

El problema práctico es mantener servicios útiles sin perder el acceso al servidor, exponer datos o confundir un despliegue saludable con una recuperación probada. Las decisiones se explican junto a sus límites y pruebas.

## Recorrido de cinco minutos

| Pregunta | Dónde mirar |
| --- | --- |
| ¿Cómo se separan administración, despliegue y agentes? | [Arquitectura y fronteras](docs/es/architecture.md) |
| ¿Qué código puedo revisar y ejecutar? | [Broker MCP](labs/bounded-mcp/server.py), [15 pruebas de origen](labs/bounded-mcp/test_server.py), [modelo de despliegue](labs/deployment/state_machine.py) |
| ¿Qué se comprobó realmente? | [Registro de evidencia](docs/es/evidence.md) |
| ¿Por qué SSH restringido y no shell genérica? | [ADR 0001](docs/es/adr/0001-bounded-access.md) |
| ¿Cómo se recupera un fallo de migración? | [Operaciones](docs/es/operations.md) y [ejercicio](docs/es/learning.md) |
| ¿Quién hizo el trabajo y cómo se usó IA? | [Procedencia y autoría](docs/es/provenance.md) |

```mermaid
flowchart LR
  Admin[Administrador] --> SSH[SSH de administración]
  Clients[Dispositivos autorizados] --> Private[LAN / Tailscale + firewall]
  Private --> DNS[Pi-hole]
  Private --> Wiki[Wiki autenticada]
  Actions[Actions: pruebas + GHCR] --> Deploy[Identidad SSH de despliegue]
  Deploy --> Gate[Copia → migración → salud]
  Gate --> API[API + PostgreSQL]
  Agents[Agentes locales] --> Restricted[SSH forzado por identidad]
  Restricted --> Broker[Broker MCP: política + auditoría]
  Broker --> Apps[Stacks delimitados]
  Broker -. consulta .-> API
```

El diagrama representa responsabilidades, no direcciones reales ni una prueba de conectividad exterior. La publicación web por proxy del MCP continúa pendiente de validación.

## Ejecutar sin servidor ni credenciales

Requiere Python 3.12 o posterior. Desde la raíz del repositorio:

```sh
python scripts/check.py
python -m unittest discover -s scripts -v
python -m unittest discover -s labs/bounded-mcp -v
python -m unittest discover -s labs/deployment -v
python labs/deployment/state_machine.py
```

Las pruebas MCP simulan Docker y Caddy; el test de proceso usa un host temporal. El modelo de despliegue solo cambia estado en memoria. Ningún comando anterior conecta al homelab, instala servicios o necesita sudo. No ejecutar directamente `labs/bounded-mcp/server.py` como root: el código conserva rutas de instalación Linux de ejemplo y operaciones privilegiadas.

Para compilar la documentación con Node.js 22 o 24 y pnpm 11.25.0:

```sh
npm install --global pnpm@11.25.0
pnpm install --frozen-lockfile
pnpm docs:build
```

## Qué demuestra y qué queda abierto

- Código derivado de una implementación real: validación de entradas, aislamiento por identidad, imágenes por digest, auditoría y bloqueos de recuperación.
- Una práctica operativa: separar pruebas locales, comprobaciones LAN, resultados comunicados y acceso exterior no verificado.
- Documentación que explica incidentes y alternativas, con versiones española e inglesa.
- Pendientes reales: acceso exterior actual, cliente Claude Code, despliegue de nuevas apps MCP, proxy público y recuperación completa ante pérdida del servidor.

Este repositorio tiene historial independiente y ejemplos neutros. No contiene el inventario, credenciales, datos de aplicaciones, instaladores del servidor ni el juego personal. Los laboratorios son material de aprendizaje, no una distribución lista para administrar otro equipo. [Licencia MIT](LICENSE).
