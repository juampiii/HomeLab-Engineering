# Procedencia y autoría

[Inicio](index.md) · [English](../en/provenance.md)

Esta edición se preparó el **2026-11-27** a partir de la wiki bilingüe, notas de operación, broker MCP y guía de despliegue de los proyectos de origen del propietario. No depende de acceso público a esos repositorios. El historial comienza aquí; no intenta reconstruir fechas de commits ni atribuir trabajo manual no acreditado.

## Papel del propietario y de los agentes

El propietario define objetivos, utiliza y administra el homelab y realiza pasos interactivos como cuentas, autorización y configuración de router. Agentes de IA participaron en implementación, scripts, pruebas, diagnóstico y documentación. Esta edición pública también se preparó con ayuda de Codex. Los resultados comunicados por el propietario se identifican como tales; no se convierten en comprobaciones independientes del agente.

No se afirma que cada línea haya sido escrita manualmente por el propietario. El valor que se puede evaluar aquí está en el sistema construido, sus restricciones, la calidad de las comprobaciones y la capacidad de explicar decisiones y límites. La guía de aprendizaje permite reproducir razonamientos sin acceder al servidor.

## Qué se extrajo y qué se creó

| Material | Tratamiento |
| --- | --- |
| Broker MCP y pruebas | Derivados del código de origen: mismo núcleo de validación y recuperación, con nombres de servicio, rutas, repositorios y endpoint de API neutros. Incluye 14 pruebas de broker y una de proceso. |
| Modelo de despliegue | Código didáctico nuevo inspirado en las reglas de la automatización HappyMeal. No es su script de producción ni garantiza equivalencia completa. |
| Arquitectura, operaciones y evidencia | Redacción nueva basada en notas fechadas; sin inventario identificable ni evidencia bruta. |
| ADR 0001 | Resumen reconstruido de una decisión documentada el 2026-11-27; no inventa alternativas históricas. |
| ADR 0002 | Decisión de esta edición pública: historial nuevo y contenido curado. |

No se copiaron recursos gráficos, fuentes o datos del juego. VitePress y Vue se obtienen del registro npm mediante pnpm; sus licencias permanecen en las dependencias distribuidas por sus autores. El código propio incluido se publica bajo MIT; consultar el archivo `LICENSE` en la raíz del repositorio.

Las rutas `/etc/homelab-mcp`, `/var/lib/homelab-mcp` y `/opt/homelab` son convenciones del ejemplo, no instrucciones para el servidor original. El prefijo `ghcr.io/example/` y los dominios `example.org` solo sirven para pruebas.
