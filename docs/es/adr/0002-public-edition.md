# ADR 0002: portfolio independiente con ejemplos reutilizables

[Inicio](../index.md) · [English](../../en/adr/0002-public-edition.md)

- Fecha: **2026-11-27**.
- Estado: aceptado para esta edición.

## Contexto

El propietario necesita enseñar el trabajo en entrevistas y usarlo para aprender. Las fuentes operativas contienen inventario, datos personales y notas históricas que necesitan interpretación.

## Opciones consideradas

1. Copiar el repositorio y sustituir identificadores: conserva demasiado contexto operativo y arriesga publicar historia o datos innecesarios.
2. Crear una edición curada con historial nuevo, código útil y ejercicios aislados: exige mantener la relación con la evidencia, pero reduce datos públicos y mejora la lectura.

## Decisión y razones

Elegir la segunda opción. Mantener el original, crear un repositorio independiente y publicar solo documentación revisada, broker adaptado, pruebas y modelo didáctico de despliegue. Revisar tanto archivos como commits; un `.gitignore` no demuestra ausencia de secretos. Mantener español e inglés equivalentes e identificar la ayuda de IA.

## Consecuencias

No se presenta un inventario público ni una copia instalable del servidor. Las pruebas públicas deben ejecutarse de nuevo. Una futura actualización requiere contrastar fuentes y registrar sus límites; el historial nuevo no acredita la cronología original. La documentación operativa y el servidor no se despliegan como parte del portfolio.
