# Eliminación de datos

> Esta página reúne en un solo lugar cómo eliminar lo que deja el uso de Rapt. Qué se guarda y dónde se explica en la [Política de privacidad](/es/privacy/).
>
> Este texto es una traducción de la versión en coreano. Si hay diferencias, prevalece la [versión en coreano](/data-deletion/).

## Primero: qué conserva el operador

Rapt no tiene registro ni inicio de sesión, y no existe un servidor del operador que guarde lo que escriben los usuarios. Mientras usas la app, el operador no acumula nada por usuario.

- **Correos de consulta**: si escribiste a support@rapt.kr, ese correo se conserva. Pídelo a la misma dirección y se eliminará.
- **Registros contra el abuso**: el valor convertido de la dirección, que sirve para contar las revisiones de textos en coreano, se elimina automáticamente después de la medianoche, hora de Corea (permanece hasta 30 días en la función de recuperación de la base de datos). No hace falta que lo pidas.

Lo que sigue explica cómo eliminar tú mismo lo que está en tus dispositivos y cuentas.

## Tus textos: eliminarlos en la app

Al eliminar un texto en la app, pasa a la **papelera**. Si lo eliminas definitivamente desde la papelera, se borra tanto del dispositivo como de iCloud, y desaparece de tus otros dispositivos con la misma cuenta. Si lo publicaste en Threads con la versión 1.2.1 o una anterior, su registro de publicación (identificadores de las publicaciones, enlace, ID de usuario de Threads de la cuenta que publicó, dónde se dividió, un valor de resumen que indica si el texto cambió después de publicarse y, en lo publicado con la versión 1.0, el texto tal como se publicó) se elimina con él.

## Eliminar todo lo que queda en tus dispositivos y en iCloud

Hazlo en este orden.

- Si conectaste una cuenta de Threads en la versión 1.2.1 o una anterior, primero toca **Disconnect Account** (desconectar la cuenta) en la app, o actualiza a la versión 1.3 o posterior y ábrela una vez. De lo contrario, la información de conexión con Threads puede quedarse en el llavero del dispositivo incluso después de eliminar la app.
- Elimina Rapt de **todos los dispositivos** que uses. Si la app queda en uno solo, los textos de ese dispositivo pueden volver a subirse después de vaciar iCloud.
- Por último, elimina de iCloud los datos restantes de Rapt. En iPhone y iPad: abre **Configuración → tu nombre en la parte superior (Cuenta de Apple) → iCloud → Almacenamiento** (o **Administrar almacenamiento de la cuenta**), elige Rapt y elimina sus datos. En Mac: en Configuración del Sistema, abre **Cuenta de Apple → iCloud**, haz clic en **Administrar**, elige Rapt y elimina sus datos.

Los archivos que exportaste (zip, Markdown, texto, imágenes) debes eliminarlos aparte, en el lugar donde los guardaste.

## Desconectar Threads

Desde Rapt 1.3, la app no se conecta a Threads. Al actualizar a la versión 1.3 o posterior y abrirla, se eliminan el token de acceso, el ID de usuario de Threads y el nombre de usuario guardados en tu dispositivo. En la versión 1.2.1 y las anteriores, tocar **Disconnect Account** (desconectar la cuenta) elimina la misma información. El operador nunca ha tenido esa información. El registro de publicación que la versión 1.2.1 y las anteriores guardaban con cada texto publicado (incluido el ID de usuario de Threads de la cuenta que publicó) permanece con ese texto en tu dispositivo y en iCloud, y se elimina cuando lo eliminas definitivamente desde la papelera.

Para revocar también el permiso en Threads, quita Rapt en **Configuración → Cuenta → Permisos de sitios web** (Website permissions) en la app de Threads.

**Rapt no puede eliminar lo que ya está publicado en Threads**: debes eliminarlo directamente en Threads.

## El servidor intermediario de la revisión en coreano y de la conexión de cuentas

La revisión de textos en coreano envía al servidor intermediario el texto por revisar, y conectar una cuenta de Threads en la versión 1.2.1 y las anteriores envía el código de autorización que entrega Threads. Ambas cosas ocurren solo cuando tú las haces, y el servidor intermediario no guarda textos, códigos ni tokens. Las solicitudes de publicación no pasan por el servidor intermediario: van directamente de la app a Threads.

## Registros de errores en el servicio de revisión

Desde el 12 de noviembre de 2026, Baikal AI (bareun.ai), que ofrece la revisión del coreano, puede conservar el contenido de una solicitud fallida para diagnosticar el error. Lo elimina en un plazo de 30 días desde que lo registra. El plazo de 30 días se aplica desde el 4 de enero de 2027; hasta el día anterior, el plazo es de tres años. Si quieres que se elimine antes, escribe a support@rapt.kr con una parte del texto y la fecha en que lo revisaste, y el operador pedirá a Baikal AI que lo elimine.

## Otras consultas

**[support@rapt.kr](mailto:support@rapt.kr)**
