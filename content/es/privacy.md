# Política de privacidad

> En vigor desde {{POLICY_FROM}} · Última revisión {{REVISED}}
>
> Este texto es una traducción de la versión en coreano. Si hay diferencias, prevalece la [versión en coreano](/privacy/).

> **Aviso de cambios**: esta política entra en vigor el {{POLICY_FROM_TEXT}}, con Rapt 1.3. Hasta el día anterior se aplica la versión en vigor desde el 21 de noviembre de 2026. Hay cinco cambios, descritos a continuación. Puedes pedir las versiones anteriores a support@rapt.kr.
>
> **Publicar en Threads** (todo el documento): esta función se quitó en Rapt 1.3. La información relacionada con Threads se procesa solo mientras usas la versión 1.2.1 o una anterior, y la política ahora lo indica. Al actualizar a la versión 1.3, la app elimina la información de conexión guardada en tu dispositivo.
>
> **Guardar como imagen** (secciones 3 y 5): se agrega que puedes guardar un texto como imagen en Fotos, en un archivo o en otra app. Las imágenes se crean en tu dispositivo y nada de esto pasa por los servidores del operador.
>
> **Cuánto tiempo conserva los registros de errores el servicio de revisión** (sección 3): desde el 4 de enero de 2027, Baikal AI, que ofrece la revisión del coreano, conserva el contenido de una solicitud fallida hasta 30 días en lugar de tres años. La política ahora lo indica.
>
> **Cuántas veces se abre el sitio web** (secciones 1, 4, 5 y 9): para saber si su difusión funciona, el operador cuenta cuántas veces se abren las páginas de rapt.kr. Solo quedan totales diarios, no se usan cookies y no se identifica a quien visita el sitio. Este punto entra en vigor el {{VISITS_FROM_TEXT}}, y antes de esa fecha no se cuenta nada. En la app no cambia nada.
>
> **Apariencia** (sección 9): ahora puedes elegir la apariencia del sitio web. Si eliges Claro u Oscuro, solo esa elección se guarda en tu navegador y no se envía al operador. Este punto entra en vigor el {{MODE_FROM_TEXT}}.

카인드닷츠 (KIND_DOTS, el “operador”) opera la app Rapt y el sitio web rapt.kr, y trata tu información personal como se describe a continuación.

## 1. Información personal que se procesa

Rapt no tiene registro ni inicio de sesión, y no contiene SDK de publicidad o de análisis ni herramientas de informes de fallas. Lo que escribes se guarda en tus dispositivos y en tu iCloud (sección 2). La información personal que procesa el operador se limita a lo siguiente.

- **Consultas por correo**: la dirección desde la que escribes y el contenido de tu consulta, incluidos los archivos adjuntos. Finalidad: responder y atender quejas y controversias. Base legal: medidas tomadas a petición de la persona interesada (Ley de Protección de Información Personal de Corea, artículo 15(1)4). Conservación: tres años desde el día en que se resuelve la consulta.
- **Intermediación de la revisión en coreano**: el texto en coreano que pides revisar y la dirección IP desde la que te conectas. Finalidad: ofrecer la revisión del coreano. Base legal: la misma disposición. Conservación: no se guarda.
- **Intermediación de la conexión con Threads (versión 1.2.1 y anteriores)**: el código de autorización y el token de acceso que emite Threads, tu ID de usuario de Threads y la dirección IP desde la que te conectas. Finalidad: obtener el token de acceso. Base legal: la misma disposición. Conservación: no se guarda.
- **Prevención del abuso**: un valor que se obtiene al convertir tu dirección IP con una clave secreta que solo tiene el operador, el número de palabras enviadas ese día y el número de solicitudes en un minuto. Finalidad: evitar el uso excesivo y el abuso automatizado. Base legal: el interés legítimo del operador (artículo 15(1)6 de la misma ley). Conservación: el conteo diario, hasta la medianoche, hora de Corea; los conteos por minuto, de uno a dos minutos.
- **Aperturas de páginas del sitio web**: la dirección de la página que abres, el nombre del sitio desde el que llegas y la dirección IP desde la que te conectas. Finalidad: saber si la difusión funciona. Base legal: el interés legítimo del operador (la misma disposición). Conservación: no se guarda; solo quedan totales diarios (sección 9).

Sin la clave, el valor usado para prevenir el abuso no permite conocer la dirección original, y el operador no lo revierte ni lo relaciona entre un día y otro. Aparte, la función de límite de solicitudes de Cloudflare cuenta durante un minuto, por dirección IP, las solicitudes de revisión en coreano y las de conexión con Threads de la versión 1.2.1 y las anteriores; ese conteo desaparece al cabo de un minuto.

Además de esto, el servidor intermediario lleva totales diarios de solicitudes y palabras por función y resultado. Esos totales no contienen nada que te identifique (ni dirección IP, ni cuenta, ni información del dispositivo) ni nada de lo que escribes.

En la etiqueta de privacidad del App Store, “Identificadores › ID del dispositivo” se refiere al valor convertido de la dirección, y “Datos de uso › Interacción con el producto” se refiere a los conteos de uso y a los totales diarios. “Contenido del usuario › Otro contenido del usuario” se refiere al contenido de las solicitudes que el servicio de revisión de la sección 3 puede conservar para diagnosticar errores. Nada de esto se vincula contigo.

## 2. Almacenamiento de lo que escribes

Tus notas y textos en Rapt, y la información que acompaña a cada texto (su estado y, si lo publicaste en Threads con la versión 1.2.1 o una anterior, dónde se dividió y su registro de publicación), se guardan en tu dispositivo y **se sincronizan, mediante tu propia cuenta de iCloud de Apple, con tus otros dispositivos que usan esa misma cuenta.** Apple guarda y protege lo que se almacena en iCloud, y se aplica la política de privacidad de Apple.

El operador no tiene un servidor que guarde tus textos y no puede acceder a ellos, incluido lo que está en iCloud. Tus textos salen de tus dispositivos y de iCloud solo cuando tú usas una de las funciones de la sección 3.

## 3. Información que sale solo cuando usas una función

**Revisión ortográfica**: los textos en español y en otros idiomas distintos del coreano se revisan en tu dispositivo y no salen de él. El texto en coreano que pides revisar se envía, a través del servidor intermediario del operador, al servicio de revisión de Baikal AI, Inc. (bareun.ai). El servidor intermediario solo reenvía el texto y no lo guarda, y el operador no lo lee. Las solicitudes que se envían a Baikal AI no llevan nada que te identifique (ni dirección IP, ni dispositivo, ni cuenta). La regla de Baikal AI es no conservar el contenido de las solicitudes, pero desde el 12 de noviembre de 2026 puede conservar en sus registros de errores el contenido de una solicitud fallida para diagnosticar el error. Lo elimina en un plazo de 30 días desde que lo registra. El plazo de 30 días se aplica desde el 4 de enero de 2027; hasta el día anterior, el plazo es de tres años (términos de uso de Baikal AI, artículo 9 y disposiciones complementarias). El servidor intermediario existe para que la clave de acceso que requiere la revisión nunca tenga que estar dentro de la app.

**Conectar una cuenta de Threads (versión 1.2.1 y anteriores)**: cuando conectas una cuenta, el paso que cambia el código de autorización que emite Threads por un token de acceso pasa por el servidor intermediario del operador, para que la clave secreta que requiere ese cambio nunca tenga que estar dentro de la app. El servidor intermediario solo reenvía el código y el token; no los guarda.

**Lo que Rapt recibe de Threads (versión 1.2.1 y anteriores)**: cuando conectas una cuenta, Rapt recibe tu ID de usuario de Threads, tu nombre de usuario y un token de acceso (válido hasta 60 días; la app lo renueva sola) y los guarda en el llavero de ese dispositivo. Cuando publicas, los identificadores de las publicaciones, el enlace, la hora de publicación, el ID de usuario de Threads de la cuenta que publicó, dónde se dividió el texto y un valor de resumen que indica si cambió después de publicarse (no permite recuperar el texto) se guardan con ese texto en tu dispositivo y en iCloud, para que una publicación interrumpida nunca continúe desde otra cuenta. En lo publicado con la versión 1.0, también se conserva el texto tal como se publicó hasta que lo edites o lo revises por primera vez. Al tocar “Disconnect Account” (desconectar la cuenta) en la app, o al actualizar a la versión 1.3 o posterior y abrirla, se elimina la información del llavero. El registro de publicación que acompaña a un texto permanece con él desde la versión 1.3 y se elimina cuando eliminas definitivamente ese texto desde la papelera. [Eliminación de datos](/es/data-deletion/) explica cómo hacerlo.

**Publicar en Threads (versión 1.2.1 y anteriores)**: cuando publicas, tu texto se envía directamente de la app a Threads (Meta) y se publica en tu cuenta. Un texto largo se divide en los puntos que confirmas y se publica como varias publicaciones de un mismo hilo. Es una publicación que tú decides, y al contenido publicado se le aplican las políticas de Threads (Meta). La publicación no pasa por el servidor intermediario.

**Copiar, enviar a otra app, guardar como archivo, guardar como imagen**: tu texto, o una imagen de él, va adonde tú elijas: el portapapeles, otra app, un archivo o Fotos. Las imágenes se crean en tu dispositivo. Cuando guardas en Fotos, la app solo agrega la imagen nueva y nunca ve las fotos que ya tienes. Nada de esto pasa por los servidores del operador, y en el lugar de destino se aplican sus propias políticas.

## 4. Tratamiento por encargo

El operador encarga el tratamiento de información personal a las empresas siguientes. Estas empresas no pueden usar la información más allá del trabajo encargado, y el operador las administra y supervisa, mediante los términos y condiciones de tratamiento de datos de cada una y la configuración de sus servicios, para mantener el mismo nivel de protección que esta política.

- Gabia Inc.: guarda las consultas por correo (Hiworks)
- Cloudflare, Inc.: opera el servidor intermediario y el servidor de conteo del sitio web, y guarda sus registros (Cloudflare Workers, Pages, D1). La transferencia fuera de Corea se describe en la sección 5
- Baikal AI, Inc.: revisión del coreano (bareun.ai)

## 5. Transferencia fuera de Corea

Cuando revisas un texto en coreano, o conectas una cuenta de Threads en la versión 1.2.1 o una anterior, la información siguiente se transfiere a Cloudflare, que opera el servidor intermediario.

- Base legal: encargo y almacenamiento necesarios para ofrecer la función que pediste (Ley de Protección de Información Personal de Corea, artículo 28-8(1)3, publicado en esta política)
- Destinatario: Cloudflare, Inc. (privacyquestions@cloudflare.com)
- Países: las solicitudes se procesan principalmente en Estados Unidos (y, según la ruta de red, pueden procesarse en centros de datos de Cloudflare de otros países); los registros se guardan en la región Asia-Pacífico de Cloudflare D1
- Datos: el texto en coreano que pides revisar; el código de autorización, el token de acceso y el ID de usuario de Threads (versión 1.2.1 y anteriores); la dirección IP desde la que te conectas; el valor convertido de la dirección, con los conteos de palabras y solicitudes
- Cuándo y cómo: se envía por una conexión de red cifrada (HTTPS) cada vez que usas una de estas funciones
- Finalidad y conservación: operar el servidor intermediario y evitar el abuso. Los textos, códigos, tokens y direcciones IP desaparecen en cuanto se procesan; el valor convertido se conserva solo durante el plazo de la sección 6
- Cómo negarte y qué efecto tiene: si no usas la revisión del coreano, ni la conexión con Threads en la versión 1.2.1 y las anteriores, no se transfiere nada. Solo dejan de estar disponibles esas funciones; escribir, copiar, revisar textos en otros idiomas, enviar a otra app, guardar como archivo y guardar como imagen siguen funcionando.

Cuando abres una página del sitio web, la dirección de esa página, el nombre del sitio desde el que llegas y la dirección IP desde la que te conectas llegan a Cloudflare por una conexión cifrada (HTTPS). El destinatario y los países son los mismos de arriba. La finalidad es contar las aperturas, y la información desaparece en cuanto se suma al total. Si desactivas JavaScript en tu navegador, no se envía nada y el sitio web sigue funcionando.

## 6. Conservación y eliminación

- Consultas por correo: se conservan tres años desde el día en que se resuelve la consulta y luego se eliminan definitivamente del buzón y de su papelera. Cuando se introduzcan pagos, los registros de quejas y controversias deberán conservarse tres años según la ley coreana de protección al consumidor en el comercio electrónico, por lo que todas las consultas siguen el mismo plazo.
- Registros contra el abuso: una tarea de limpieza que se ejecuta cada minuto elimina de la base de datos el conteo diario después de la medianoche, hora de Corea, y los conteos por minuto al cabo de uno o dos minutos. Los registros eliminados permanecen hasta 30 días en la función de recuperación de la base de datos de Cloudflare y luego desaparecen.
- El operador no conserva ninguna otra información personal ni genera documentos en papel.

## 7. Medidas de seguridad

- Toda la comunicación entre la app, el servidor intermediario y los servicios externos se cifra con HTTPS.
- La clave de la revisión del coreano, el secreto de la app de Threads y la clave de conversión de direcciones no están en la app; solo están en el almacén de secretos del servidor intermediario.
- El servidor intermediario funciona con el registro de solicitudes desactivado y no guarda textos, tokens ni direcciones IP.
- El token de acceso de Threads recibido en la versión 1.2.1 y las anteriores se guarda solo en el llavero de tu dispositivo (solo en ese dispositivo) y se elimina cuando actualizas a la versión 1.3 o posterior y abres la app.
- El acceso de administración al servidor intermediario y al buzón lo tiene una sola persona, el operador.

## 8. Entrega a terceros

El operador no entrega ni vende tu información personal a terceros. El tratamiento por encargo de la sección 4, y los envíos a otras apps (y, en la versión 1.2.1 y las anteriores, las publicaciones en Threads) que haces tú, no son entrega a terceros.

**Solicitudes de autoridades públicas**: el operador no guarda los textos ni la información de cuenta de los usuarios, así que hay poco que entregar aunque una autoridad policial u otra autoridad pública solicite información. Si llega una solicitud, el operador primero comprueba que tenga fundamento legal y que siga el procedimiento debido, como una orden judicial. Si carece de fundamento o parece ilegal, la rechaza o la impugna por las vías que prevé la ley. Cuando deba cumplirla, el operador entrega solo lo mínimo necesario dentro de su alcance y lleva un registro de la autoridad solicitante, la solicitud, su fundamento legal y la respuesta del operador.

## 9. Cookies y recopilación automática

La app Rapt no usa cookies, herramientas de análisis ni medios similares de recopilación automática.

En el sitio web (rapt.kr), el operador cuenta cuántas veces se abren las páginas para saber si su difusión funciona. Cuando abres una página, la dirección de esa página y el nombre del sitio desde el que llegas se envían al servidor de conteo del operador (Cloudflare). El servidor los usa solo para sumar uno a un total diario por página y tipo de origen (como Threads, Google o una dirección escrita directamente). No queda registro de cada visita.

El sitio web no usa cookies, y el operador no puede saber si la misma persona ha vuelto. Si eliges Claro u Oscuro en Apariencia, solo esa elección se guarda en tu navegador. No se envía al operador y se borra cuando vuelves a Sistema. Tu dirección IP llega a Cloudflare como parte de la conexión, pero el operador no la ve ni la guarda. Si desactivas JavaScript en tu navegador, tu visita no se cuenta.

El sitio web se aloja en GitHub Pages (GitHub, Inc., Estados Unidos), y GitHub puede registrar las direcciones IP de los visitantes por seguridad del servicio. El operador no recibe esos registros.

## 10. Tratamiento en la plataforma de Apple

Rapt se distribuye en el App Store de Apple. La política de privacidad de Apple rige aparte el tratamiento que ocurre cuando descargas, pagas (si más adelante se introducen pagos) o actualizas la app en el App Store, y ese tratamiento está fuera del control del operador.

## 11. Información personal de menores

Rapt no pregunta tu edad ni recopila por separado información personal de menores. Si una persona menor de 14 años escribe por correo, la información se trata solo en la medida necesaria para responder.

## 12. Tus derechos y cómo ejercerlos

Tú, tu representante legal o una persona autorizada pueden pedir en cualquier momento ver, corregir o eliminar la información personal que el operador trata sobre ti, o que se detenga su tratamiento. Escribe a support@rapt.kr y recibirás el resultado en un plazo de 10 días; si la ley obliga a negarlo, se te explicará por qué. Lo único que el operador conserva por usuario son las consultas por correo y el valor convertido de la dirección, que se elimina automáticamente a la medianoche, hora de Corea.

Puedes eliminar por tu cuenta los textos guardados en la app. **El contenido sincronizado con iCloud permanece en iCloud después de eliminar la app. Sigue visible en tus otros dispositivos con la misma cuenta y vuelve si reinstalas la app.** Los pasos para eliminar todo están en [Eliminación de datos](/es/data-deletion/).

## 13. Dónde pedir ayuda

Si necesitas asesoría o reparación por una vulneración de tu información personal, puedes acudir a estas instituciones de Corea.

- Comité de Mediación de Controversias sobre Información Personal: 1833-6972 (www.kopico.go.kr)
- Centro de Denuncias de Vulneración de Información Personal: 118 (privacy.kisa.or.kr)
- Fiscalía Suprema: 1301 (www.spo.go.kr)
- Agencia Nacional de Policía: 182 (ecrm.police.go.kr)

## 14. Cambios en esta política

Esta política se actualiza cuando cambian el servicio o la forma de tratar los datos, y los cambios y su fecha de entrada en vigor se publican en esta página. Los cambios desfavorables para los usuarios, o importantes por otra razón, se publican al menos siete días antes de entrar en vigor y también se anuncian en las notas de actualización de la app. Puedes pedir las versiones anteriores a support@rapt.kr.

## 15. Responsable de privacidad

Para consultas, quejas y reparaciones sobre privacidad, escribe a:

- Responsable de privacidad: 김재민
- Correo: support@rapt.kr
