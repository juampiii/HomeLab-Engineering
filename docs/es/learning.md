# Aprender ejecutando

[Inicio](index.md) · [English](../en/learning.md)

Los comandos siguientes se ejecutan desde la raíz del repositorio con Python 3.12+. No requieren Docker, acceso al servidor ni credenciales. Cada prueba usa estado temporal o memoria; no se modifica la configuración Linux del PC.

## 1. Entender la frontera de permisos

```sh
python -m unittest discover -s labs/bounded-mcp -v
```

Leer `test_permissions_and_injection` y `test_create_template_and_identity_isolation`. Identificar por qué un prefijo de app, repositorio de imagen y conjunto de herramientas son controles diferentes. La política del ejemplo autoriza dos identidades; los valores de digest son ficticios.

Ejercicio: añadir un caso de ruta con salto de línea o una imagen sin digest. El resultado esperado es `Rejected` antes de llamar Docker. Después explicar por qué validar solo el JSON Schema anunciado al cliente no basta: el servidor también debe validar argumentos.

## 2. Seguir una conversación MCP

Leer `test_stdio.py` y `probe.py`. El test arranca un proceso hijo con política temporal y simula identidad POSIX/bloqueo cuando corre en Windows. Prueba `initialize`, listado y consulta sin mutaciones. Ese reemplazo existe solo en el arnés; el servidor no tiene un interruptor para saltarse identidad.

Ejercicio: enviar `tools/list` antes de inicializar y verificar el error; comparar una herramienta rechazada con un método JSON-RPC desconocido. No conectar el probe a una máquina real para este ejercicio.

## 3. Pensar en fallos antes de migrar

```sh
python labs/deployment/state_machine.py
python -m unittest discover -s labs/deployment -v
```

La salida muestra un despliegue saludable y otro que queda bloqueado tras una migración fallida. El modelo no llama a sistemas externos. Añadir un test que intente una ejecución más antigua y otro que intente reutilizar número con distinto SHA: ambos deben rechazarse. Buscar los tests ya incluidos antes de escribir duplicados.

Ejercicio avanzado: diseñar una recuperación explícita que requiera evidencia de versión, esquema y salud. Explicar qué prueba adicional necesitaría un `pg_restore` real contra PostgreSQL temporal y por qué una copia legible no es suficiente. No añadir un borrado automático del bloqueo.

## 4. Revisar una afirmación operativa

Elegir una fila de [evidencia](evidence.md). Escribir tres frases: qué se sabe, cómo se comprobó y qué sigue sin demostrar. Ejemplo: una consulta por LAN no acredita acceso desde datos móviles.

Para conversar en entrevista: explicar un fallo real de orden de reglas, el límite de rollback de imágenes y la razón para conservar separados los canales Actions y MCP. Si no se ha ejecutado personalmente una prueba, decirlo.

## 5. Mantener la publicación

```sh
python scripts/check.py
pnpm install --frozen-lockfile
pnpm docs:build
```

El chequeo verifica equivalencia de páginas, enlaces locales y patrones sensibles en archivos públicos. Con `--history` revisa los blobs y metadatos de commits alcanzables. Es una defensa adicional con límites: requiere también revisión humana contextual. La CI no se conecta a infraestructura ni despliega.
