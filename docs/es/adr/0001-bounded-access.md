# ADR 0001: operaciones MCP delimitadas por SSH

[Inicio](../index.md) · [English](../../en/adr/0001-bounded-access.md)

- Fecha: **2026-11-27**.
- Estado: resumen público reconstruido de la decisión de origen; instalado y consultas LAN comprobadas, despliegue de apps y proxy pendientes.
- Evidencia: ADR de MCP y notas de pruebas del proyecto de origen, resumidas en [evidencia](../evidence.md).

## Contexto

Los clientes locales Codex y Claude necesitan consultar el servidor y operar apps con permisos limitados. La API existente ya tiene un canal de despliegue por Actions que no debe poder saltarse.

## Opciones consideradas en la fuente

1. MCP stdio sobre SSH existente o un endpoint MCP Streamable HTTP con autenticación propia.
2. Shell/socket Docker genéricos o un broker con operaciones delimitadas.
3. Puertos públicos por aplicación o HTTPS compartido mediante proxy.

## Decisión y razones

Usar stdio sobre SSH, identidad independiente por agente y comando forzado. Un broker root valida herramientas, nombres, imágenes por digest y ámbitos. Plantillas fijas para apps y proxy solo para nombres aprobados; publicación desactivada hasta preparación administrativa. Evita añadir un endpoint MCP público con una frontera de autenticación nueva.

La API conserva Actions como única vía de despliegue; MCP consulta salud sin migrar ni borrar bloqueos. DNS, router y TLS requieren trabajo administrativo separado.

## Consecuencias

El broker root debe ser revisado y protegido. Clientes sin SSH local no quedan cubiertos. La plantilla actual no resuelve persistencia ni migraciones arbitrarias. El rollback de imágenes no restaura datos. Una recarga local del proxy no acredita HTTPS exterior. La edición pública conserva pruebas simuladas y no constituye una instalación nueva.
