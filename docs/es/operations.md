# Operaciones y recuperación

[Inicio](index.md) · [English](../en/operations.md)

Esta página explica el procedimiento de origen sin ofrecer órdenes para modificar el servidor. El [laboratorio](learning.md) reproduce las reglas de decisión en memoria.

## Despliegue de API

1. Actions ejecuta pruebas, publica API y migrador en GHCR y solicita SHA y número de ejecución por SSH restringido.
2. El servidor serializa, rechaza ejecuciones antiguas y bloquea si queda una recuperación pendiente. Compose y secretos son administrados por root.
3. Hace copia previa completa y verifica el archivo antes de empezar migraciones. Un índice válido no demuestra que se pueda restaurar.
4. Migra, arranca y comprueba `/health` y `/api/recipes`. Un 404 en `/` no basta para diagnosticar caída de la API.
5. Registra la versión saludable. Conserva como máximo tres copias completas según la política probada de forma aislada.

Si falla antes de migrar, la automatización intenta recuperar el contenedor anterior cuando proceda. Si comenzó la migración, deja un bloqueo de recuperación: volver a una imagen anterior no deshace el esquema. El despliegue está unido a la conexión SSH y al timeout de Actions; una interrupción requiere inspección.

## Recuperación deliberada

Suspender nuevas solicitudes no cancela una migración en curso. El administrador revisa versión, esquema y logs privados; preserva la copia y decide una combinación compatible de imagen y datos. Una restauración se ensaya primero en una base temporal separada. La API y el outbox no deben conectarse a esa base. Eliminar únicamente la base creada por el ensayo y comprobar la limpieza.

Eliminar el bloqueo solo tras conocer el estado de aplicación y esquema y repetir las comprobaciones. Ni MCP ni CI deben borrarlo como atajo. Las copias en el mismo disco no protegen frente a pérdida del equipo.

## Red y wiki

Antes de cambiar firewall o subred, preparar reversión temporizada, conservar una sesión y probar una conexión SSH nueva. Comprobar DNS UDP y TCP desde un cliente, no solo desde el servidor. Revisar el orden de reglas y conservar las cadenas de Docker. No restaurar una copia antigua sin comparar los cambios posteriores.

El publicador de la wiki valida contenido estático y cambia de versión de forma atómica. Comprobar autenticación, recursos y páginas de ambos idiomas antes de retirar una reversión. Una respuesta local del proxy no demuestra acceso HTTPS exterior.

## Broker MCP

El ejemplo conserva marcadores de recuperación para apps y proxy, bloqueo entre procesos y auditoría con hashes de argumentos. No permite shell, Compose libre o escritura DNS. Los administradores deben preparar política, permisos y rutas root antes de cualquier instalación independiente. La publicación viene desactivada. El archivo de auditoría es parte del sistema de confianza; no demuestra resistencia frente a un administrador root malicioso.
