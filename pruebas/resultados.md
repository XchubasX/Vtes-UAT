# Resultados de las pruebas

**❌ 1 FALLA(S)** — 688 de 689 casos pasaron.

- Fecha: 14/12/2026 21:56 (hora de Ciudad de México)
- Versión probada: `25fa657` + cambios aún sin guardar
- Duración: 105 s
- Grupos corridos: todos
- Cómo se prueba: navegador automatizado con Firebase simulado (no toca datos reales). No sustituye la revisión en el sitio de pruebas: estilos y servicios de Google reales solo se ven ahí.

## Qué falló

| Grupo | Caso | Detalle |
|---|---|---|
| Página de estadísticas: acceso y conteo de personas | «¿Se llenan?»: dos barras por semana y un solo número en la última |  |

## Resumen por grupo

| # | Grupo | Casos | Resultado |
|---|---|---|---|
| 1 | Página principal: sesión, mesas, suplentes y veto | 44 | ✅ |
| 2 | Limpieza de vencidas, eventos semanales, salir, editar horario y cerrar | 16 | ✅ |
| 3 | Fichas de estadísticas por cuenta y guardado separado | 19 | ✅ |
| 4 | Aviso de bienvenida y experiencia de uso | 26 | ✅ |
| 5 | Las 3 páginas: config.js, comun.js, 💬, "Acerca de" y aviso legal | 49 | ✅ |
| 6 | Arranque: enlace por ciudad y enlace directo a una mesa | 9 | ✅ |
| 7 | Sitio servido como en GitHub, con sus archivos separados | 8 | ✅ |
| 8 | Orden de Asientos: confirmados, una mesa y reparto en mesas | 9 | ✅ |
| 9 | Página de estadísticas: acceso y conteo de personas | 35 | ❌ 1 falla(s) |
| 10 | Revisión del código: sintaxis, versiones e integridad | 28 | ✅ |
| 11 | Tarjetas: fecha y hora al frente, datos de la partida siempre visibles | 39 | ✅ |
| 12 | Ícono del sitio e instalación en el celular | 11 | ✅ |
| 13 | Mesas privadas: plegadas al final de la lista | 22 | ✅ |
| 14 | Aparatos: Android, iPhone, iPad, computadora y navegadores dentro de apps | 66 | ✅ |
| 15 | Cloudflare: enlaces de ciudad en GitHub y en dominio propio; qué se publica | 19 | ✅ |
| 16 | Mudanza: salto automático a eternalschedule.com y aviso «¿Despertando del Torpor?» | 82 | ✅ |
| 17 | Botón «Ligas y torneos» (enlace al sitio de ligas del mismo entorno) | 7 | ✅ |
| 18 | Modo app desde el ícono e inicio de sesión con Google por nuestro dominio | 17 | ✅ |
| 19 | Avisos de mesa en el celular (completa, suplente que entra y aviso previo) | 96 | ✅ |
| 20 | Sin botón «Juez de reglas» (juez desactivado) | 5 | ✅ |
| 21 | Meia Lua como plataforma | 53 | ✅ |
| 22 | Succubus Club: enlace a la sala | 19 | ✅ |
| 23 | Link de mapa y WhatsApp (presenciales) | 10 | ✅ |

## Todos los casos

### 1. Página principal: sesión, mesas, suplentes y veto

| # | Caso | Resultado |
|---|---|---|
| 1 | mesa antigua visible con sus jugadores (sin sesión) | ✅ |
| 2 | sin sesión no se ven botones de gestión | ✅ |
| 3 | la barra de sesión ofrece entrar | ✅ |
| 4 | al unirse sin sesión aparece la ventana de Google | ✅ |
| 5 | tras iniciar sesión se abre la ventana para unirse | ✅ |
| 6 | se guarda signups/uidA con nick y hora del servidor | ✅ |
| 7 | contador virtualJoins +1 | ✅ |
| 8 | Ana aparece como "tú" con botón Salir | ✅ |
| 9 | ya anotada: no aparece el botón para unirse otra vez | ✅ |
| 10 | Ana no organiza la mesa vieja: sin gestión | ✅ |
| 11 | con sesión, el formulario de crear se abre directo | ✅ |
| 12 | crear mesa: se guarda la mesa nueva | ✅ |
| 13 | mesa nueva con ownerUid y utcMs, sin PIN ni lista vieja | ✅ |
| 14 | la organizadora queda anotada en signups | ✅ |
| 15 | aparece la ventana "¡Mesa creada con éxito!" | ✅ |
| 16 | la organizadora ve sus botones de gestión | ✅ |
| 17 | la organizadora puede anotar a otra persona | ✅ |
| 18 | al anotar a otra persona el nick viene vacío | ✅ |
| 19 | persona anotada con llave aleatoria y la cuenta de la organizadora | ✅ |
| 20 | Beto no ve gestión en una mesa ajena | ✅ |
| 21 | un nick repetido (sin importar mayúsculas) se rechaza | ✅ |
| 22 | Beto queda anotado con su cuenta | ✅ |
| 23 | Beto no ve × para quitar a otros | ✅ |
| 24 | mesa llena (5 de 5) dice "Mesa llena" y ofrece suplente | ✅ |
| 25 | Eli aparece como suplente 1 con su botón de salir | ✅ |
| 26 | la ficha de estadísticas registra al suplente | ✅ |
| 27 | la organizadora ve × en los demás jugadores | ✅ |
| 28 | aviso: Eli (suplente) ocupa la plaza | ✅ |
| 29 | Beto quitado de la mesa | ✅ |
| 30 | el suplente que sube cuenta como unión | ✅ |
| 31 | la ficha registra al suplente promovido | ✅ |
| 32 | ya no hay suplentes en la tarjeta | ✅ |
| 33 | la barra muestra "Administrador" | ✅ |
| 34 | la administradora puede gestionar la mesa antigua | ✅ |
| 35 | Caro vetada y quitada de la mesa | ✅ |
| 36 | una cuenta vetada se muestra bloqueada | ✅ |
| 37 | una cuenta vetada no puede unirse | ✅ |
| 38 | la administradora quita un registro antiguo (Old1) | ✅ |
| 39 | evento presencial: se guarda la hora de llegada del organizador | ✅ |
| 40 | contador de eventos presenciales +1 | ✅ |
| 41 | el jugador edita su propia hora de llegada | ✅ |
| 42 | tras cerrar sesión no hay botones de gestión | ✅ |
| 43 | sin errores de JavaScript | ✅ |
| 44 | dentro de WhatsApp (Android) pide abrir en Chrome | ✅ |

### 2. Limpieza de vencidas, eventos semanales, salir, editar horario y cerrar

| # | Caso | Resultado |
|---|---|---|
| 1 | sin sesión no se intenta limpiar nada | ✅ |
| 2 | la mesa vencida no se muestra | ✅ |
| 3 | con sesión, la mesa vencida se borra | ✅ |
| 4 | evento semanal: solo cambia fecha y se vacían las listas | ✅ |
| 5 | evento semanal: nueva fecha dentro de lo que permiten las reglas | ✅ |
| 6 | Beto sale de la mesa por su cuenta | ✅ |
| 7 | editar horario guarda utcTime y utcMs juntos | ✅ |
| 8 | editar solo el horario no cambia el nombre | ✅ |
| 9 | la ventana se llama "Editar mesa" y trae el nombre actual | ✅ |
| 10 | cambiar solo el nombre lo guarda (sin espacios) y deja el horario igual | ✅ |
| 11 | la tarjeta muestra el nombre nuevo | ✅ |
| 12 | cambiar nombre y horario a la vez guarda los dos | ✅ |
| 13 | un nombre vacío no se guarda | ✅ |
| 14 | el campo de nombre limita a 60 caracteres | ✅ |
| 15 | la organizadora cierra su mesa | ✅ |
| 16 | sin errores de JavaScript | ✅ |

### 3. Fichas de estadísticas por cuenta y guardado separado

| # | Caso | Resultado |
|---|---|---|
| 1 | al crear se guarda una ficha | ✅ |
| 2 | al crear: la ficha guarda la cuenta del organizador | ✅ |
| 3 | persona anotada por el organizador: cuenta por nick, no por cuenta | ✅ |
| 4 | cada jugador que se une queda con su cuenta | ✅ |
| 5 | mesa con 5 jugadores: queda marcada como llena y como "llegó a 5" | ✅ |
| 6 | el suplente no cuenta como jugador (solo en suplentes) | ✅ |
| 7 | el suplente que sube queda con su cuenta; el que salió se conserva | ✅ |
| 8 | sin errores de JavaScript | ✅ |
| 9 | el nombre de la mesa está limitado a 60 caracteres | ✅ |
| 10 | si las estadísticas fallan, la mesa se crea igual y aparece el aviso de éxito | ✅ |
| 11 | las estadísticas rechazadas no se guardan | ✅ |
| 12 | mesa y estadísticas se guardan en pasos separados | ✅ |
| 13 | sin errores de JavaScript (estadísticas rechazadas) | ✅ |
| 14 | con la regla real: al crear, la ficha guarda al organizador | ✅ |
| 15 | con la regla real: quien se une a una mesa ya creada queda registrado | ✅ |
| 16 | con la regla real: la mesa de 4 queda marcada como llena | ✅ |
| 17 | mesa con 4 jugadores: NO queda marcada como "llegó a 5" | ✅ |
| 18 | con la regla real: el organizador de la ficha no cambia | ✅ |
| 19 | sin errores de JavaScript (regla de owner) | ✅ |

### 4. Aviso de bienvenida y experiencia de uso

| # | Caso | Resultado |
|---|---|---|
| 1 | sin sesión se ve el aviso de bienvenida | ✅ |
| 2 | botón grande "Entrar con Google" visible | ✅ |
| 3 | "Entendido" oculta el aviso | ✅ |
| 4 | el aviso no vuelve tras recargar | ✅ |
| 5 | el botón del aviso abre el inicio de sesión | ✅ |
| 6 | con sesión desaparecen el aviso y el botón | ✅ |
| 7 | sin errores de JavaScript (aviso) | ✅ |
| 8 | con 4 jugadores dice "Lista para jugar" y "4 de 5" | ✅ |
| 9 | con 5 jugadores dice "Mesa llena" y "5 de 5" | ✅ |
| 10 | mesa del ícono con 4: 4 lugares iluminados, 1 libre y centro verde | ✅ |
| 11 | mesa del ícono con 5: los 5 lugares iluminados | ✅ |
| 12 | el dibujo se oculta a lectores de pantalla (el texto ya lo dice) | ✅ |
| 13 | ya no aparece "Mesa Completa" | ✅ |
| 14 | no quedan textos de 10–11 px | ✅ |
| 15 | botones × con descripción para lectores de pantalla | ✅ |
| 16 | zona táctil ampliada en × | ✅ |
| 17 | quitar suplente con descripción | ✅ |
| 18 | ✏️ más grande y con descripción | ✅ |
| 19 | 💬 con descripción | ✅ |
| 20 | sin errores de JavaScript (tarjetas) | ✅ |
| 21 | mientras llegan los datos dice "Cargando mesas…" | ✅ |
| 22 | al cambiar de pestaña sigue diciendo "Cargando" (no "no hay mesas") | ✅ |
| 23 | al llegar los datos aparecen las mesas | ✅ |
| 24 | sin errores de JavaScript (carga lenta) | ✅ |
| 25 | si Firebase falla muestra "No se pudo conectar" y botón para recargar | ✅ |
| 26 | sin errores de JavaScript (sin conexión) | ✅ |

### 5. Las 3 páginas: config.js, comun.js, 💬, "Acerca de" y aviso legal

| # | Caso | Resultado |
|---|---|---|
| 1 | index.html: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 2 | sorteo.html: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 3 | estadisticas.html: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 4 | comun.js: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 5 | js/arranque.js: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 6 | js/avisos.js: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 7 | js/compartir.js: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 8 | js/fechas.js: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 9 | js/mesas.js: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 10 | js/sesion.js: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 11 | js/tarjetas.js: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 12 | js/ventanas.js: no contiene datos propios del sitio (todo en config.js) | ✅ |
| 13 | index.html: sin errores de JavaScript | ✅ |
| 14 | index.html: franja de pruebas visible según config.js | ✅ |
| 15 | index.html: Firebase arranca con el proyecto de config.js (vtes-uat) | ✅ |
| 16 | index.html: App Check se activa con la clave de config.js | ✅ |
| 17 | index.html: escapeHtml protege el texto | ✅ |
| 18 | index.html: normalizePlayer entiende "Jesus 8:05" | ✅ |
| 19 | index.html: botón 💬 visible | ✅ |
| 20 | index.html: 💬 abre su ventana | ✅ |
| 21 | index.html: 💬 envía el mensaje por EmailJS indicando la página (index) | ✅ |
| 22 | index.html: 💬 confirma el envío | ✅ |
| 23 | index.html: ya no hay botón "?" en el encabezado | ✅ |
| 24 | index.html: el pie "Acerca de · Aviso legal" abre la ventana | ✅ |
| 25 | index.html: la ventana abre desde arriba ("Cómo funciona"), no en lo legal | ✅ |
| 26 | index.html: aviso legal Dark Pack completo (logo, no oficial, texto de Paradox) | ✅ |
| 27 | index.html: Escape cierra "Acerca de" | ✅ |
| 28 | sorteo.html: sin errores de JavaScript | ✅ |
| 29 | sorteo.html: franja de pruebas visible según config.js | ✅ |
| 30 | sorteo.html: Firebase arranca con el proyecto de config.js (vtes-uat) | ✅ |
| 31 | sorteo.html: App Check se activa con la clave de config.js | ✅ |
| 32 | sorteo.html: escapeHtml protege el texto | ✅ |
| 33 | sorteo.html: normalizePlayer entiende "Jesus 8:05" | ✅ |
| 34 | sorteo.html: botón 💬 visible | ✅ |
| 35 | sorteo.html: 💬 abre su ventana | ✅ |
| 36 | sorteo.html: 💬 envía el mensaje por EmailJS indicando la página (sorteo) | ✅ |
| 37 | sorteo.html: 💬 confirma el envío | ✅ |
| 38 | sorteo.html: ya no hay botón "?" en el encabezado | ✅ |
| 39 | sorteo.html: el pie "Acerca de · Aviso legal" abre la ventana | ✅ |
| 40 | sorteo.html: la ventana abre desde arriba ("Cómo funciona"), no en lo legal | ✅ |
| 41 | sorteo.html: aviso legal Dark Pack completo (logo, no oficial, texto de Paradox) | ✅ |
| 42 | sorteo.html: Escape cierra "Acerca de" | ✅ |
| 43 | estadisticas.html: sin errores de JavaScript | ✅ |
| 44 | estadisticas.html: franja de pruebas visible según config.js | ✅ |
| 45 | estadisticas.html: Firebase arranca con el proyecto de config.js (vtes-uat) | ✅ |
| 46 | estadisticas.html: App Check se activa con la clave de config.js | ✅ |
| 47 | estadisticas.html: escapeHtml protege el texto | ✅ |
| 48 | estadisticas.html: sin botón 💬 (a propósito) | ✅ |
| 49 | al cambiar esPruebas, la franja aparece o desaparece | ✅ |

### 6. Arranque: enlace por ciudad y enlace directo a una mesa

| # | Caso | Resultado |
|---|---|---|
| 1 | enlace por ciudad: abre Presencial filtrado a Zaragoza | ✅ |
| 2 | enlace por ciudad: deja la dirección limpia (/Zaragoza) | ✅ |
| 3 | sin errores de JavaScript (enlace por ciudad) | ✅ |
| 4 | enlace directo: abre la pestaña correcta y muestra la mesa | ✅ |
| 5 | al arrancar escribe la zona horaria de quien visita (con nombre legible) | ✅ |
| 6 | la zona horaria está dentro de la ventana Acerca de, no en el encabezado | ✅ |
| 7 | encabezado: ícono, "ELYSIUM / The Eternal Schedule" y la sesión (sin "?") | ✅ |
| 8 | título de la pestaña con el nombre nuevo | ✅ |
| 9 | sin errores de JavaScript (enlace directo) | ✅ |

### 7. Sitio servido como en GitHub, con sus archivos separados

| # | Caso | Resultado |
|---|---|---|
| 1 | index.html: sin errores de JavaScript | ✅ |
| 2 | index.html: carga los datos (Mesa Real) | ✅ |
| 3 | sorteo.html?tableId=m1: sin errores de JavaScript | ✅ |
| 4 | sorteo.html?tableId=m1: carga los datos (Ana) | ✅ |
| 5 | estadisticas.html: sin errores de JavaScript | ✅ |
| 6 | todos los archivos propios responden (sin 404) | ✅ |
| 7 | cada archivo de js/ se usa en la página principal | ✅ |
| 8 | config.js y comun.js se cargan | ✅ |

### 8. Orden de Asientos: confirmados, una mesa y reparto en mesas

| # | Caso | Resultado |
|---|---|---|
| 1 | carga los confirmados: primero los antiguos, luego por orden de llegada | ✅ |
| 2 | muestra el nombre del evento | ✅ |
| 3 | una mesa: el resultado incluye a los 5 con su presa | ✅ |
| 4 | reparto: 9→5+4, 10→5+5, 11→5+5 y 1 sin mesa, 7→5 y 2, 6→5 y 1, 8→4+4, 3→3 sin mesa | ✅ |
| 5 | se pueden agregar nombres a mano | ✅ |
| 6 | varias mesas: 9 jugadores quedan en 2 mesas, sin "Mesa Incompleta" | ✅ |
| 7 | varias mesas con 7: una mesa de 5 y "Mesa Incompleta" con 2 | ✅ |
| 8 | el sorteo no escribe nada en la base de datos | ✅ |
| 9 | sin errores de JavaScript | ✅ |

### 9. Página de estadísticas: acceso y conteo de personas

| # | Caso | Resultado |
|---|---|---|
| 1 | sin sesión: botón "Entrar con Google" y sin datos | ✅ |
| 2 | no hay campo de contraseña | ✅ |
| 3 | cuenta sin permiso: mensaje "sin acceso" y Cerrar sesión | ✅ |
| 4 | un lector de estadísticas ve los datos | ✅ |
| 5 | el lector no borra ni escribe nada | ✅ |
| 6 | al cambiar a una cuenta sin permiso se ocultan los datos | ✅ |
| 7 | cerrar sesión regresa al botón de entrar | ✅ |
| 8 | el administrador ve las estadísticas | ✅ |
| 9 | se dibujan las cifras | ✅ |
| 10 | avisos: sin datos dice «Todavía nadie ha activado los avisos» | ✅ |
| 11 | sin errores de JavaScript (acceso) | ✅ |
| 12 | avisos: «Personas con avisos» 3 de 5 que jugaron virtuales en 30 días (60%) | ✅ |
| 13 | avisos: «Aparatos con avisos» 4 | ✅ |
| 14 | avisos: tipo de aparato con Android 2 (50%), iPhone 1 y «Sin dato» 1 | ✅ |
| 15 | avisos: 30 minutos 3 (75%) y 15 minutos 1 (25%) | ✅ |
| 16 | avisos: explica «Sin dato» y que no se guarda quién es quién | ✅ |
| 17 | avisos: el recuadro va después de «¿Se usan los suplentes?» | ✅ |
| 18 | avisos: nada se sale de la pantalla en celular (390 px) | ✅ |
| 19 | sin errores de JavaScript (avisos en estadísticas) | ✅ |
| 20 | personas este mes: 3 (A, E, F) | ✅ |
| 21 | personas nuevas este mes: 2 (E, F) | ✅ |
| 22 | regresaron: 1 de las 3 del mes pasado (33%) | ✅ |
| 23 | personas que organizan en 3 meses: 3 (A, B, E) | ✅ |
| 24 | sin errores de JavaScript (personas) | ✅ |
| 25 | sin datos de cuentas: mensaje de espera | ✅ |
| 26 | sin errores de JavaScript (sin datos de cuentas) | ✅ |
| 27 | cifra del resumen: «Mesas virtuales que llegaron a 5» 40% (2 de 5) y 1 que se quedó en 4 | ✅ |
| 28 | «¿Se llenan?»: 40% llegaron a 5, 1 (20%) se quedó en 4 y 2 con 3 o menos | ✅ |
| 29 | «¿Se llenan?»: leyenda con «Llegaron a 5» y «Se quedaron en 4» | ✅ |
| 30 | «¿Se llenan?»: dos barras por semana y un solo número en la última | ❌  |
| 31 | mapa de calor: solo cuenta las 2 mesas que llegaron a 5 | ✅ |
| 32 | mapa de calor: el texto explica que son mesas de 5 | ✅ |
| 33 | tabla de formatos: la columna se llama «Llegaron a 5» | ✅ |
| 34 | tabla de formatos: Standard 33% (1 de 3) y «+1 en 4» debajo | ✅ |
| 35 | sin errores de JavaScript (mesas de 4 y de 5) | ✅ |

### 10. Revisión del código: sintaxis, versiones e integridad

| # | Caso | Resultado |
|---|---|---|
| 1 | config.js: sintaxis correcta | ✅ |
| 2 | comun.js: sintaxis correcta | ✅ |
| 3 | js/arranque.js: sintaxis correcta | ✅ |
| 4 | js/avisos.js: sintaxis correcta | ✅ |
| 5 | js/compartir.js: sintaxis correcta | ✅ |
| 6 | js/fechas.js: sintaxis correcta | ✅ |
| 7 | js/mesas.js: sintaxis correcta | ✅ |
| 8 | js/sesion.js: sintaxis correcta | ✅ |
| 9 | js/tarjetas.js: sintaxis correcta | ✅ |
| 10 | js/ventanas.js: sintaxis correcta | ✅ |
| 11 | index.html: sintaxis correcta del código dentro de la página | ✅ |
| 12 | index.html: todos los archivos propios que carga existen | ✅ |
| 13 | index.html: carga config.js antes que comun.js | ✅ |
| 14 | index.html: config.js y comun.js van dentro del <body> (App Check lo necesita) | ✅ |
| 15 | index.html: los programas de jsDelivr tienen versión fija y huella de integridad | ✅ |
| 16 | index.html: arranque.js se carga al final | ✅ |
| 17 | index.html: todos los archivos de js/ con la misma versión ?v= | ✅ |
| 18 | sorteo.html: sintaxis correcta del código dentro de la página | ✅ |
| 19 | sorteo.html: todos los archivos propios que carga existen | ✅ |
| 20 | sorteo.html: carga config.js antes que comun.js | ✅ |
| 21 | sorteo.html: config.js y comun.js van dentro del <body> (App Check lo necesita) | ✅ |
| 22 | sorteo.html: los programas de jsDelivr tienen versión fija y huella de integridad | ✅ |
| 23 | estadisticas.html: sintaxis correcta del código dentro de la página | ✅ |
| 24 | estadisticas.html: todos los archivos propios que carga existen | ✅ |
| 25 | estadisticas.html: carga config.js antes que comun.js | ✅ |
| 26 | estadisticas.html: config.js y comun.js van dentro del <body> (App Check lo necesita) | ✅ |
| 27 | estadisticas.html: los programas de jsDelivr tienen versión fija y huella de integridad | ✅ |
| 28 | las 3 páginas usan la misma versión ?v= de config.js y comun.js | ✅ |

### 11. Tarjetas: fecha y hora al frente, datos de la partida siempre visibles

| # | Caso | Resultado |
|---|---|---|
| 1 | la tarjeta empieza con la fecha, luego la hora y después el nombre | ✅ |
| 2 | la fecha lleva el día completo ("martes 30 sep") | ✅ |
| 3 | el cupo va junto a la fecha: "Faltan 2" y "3 de 5" | ✅ |
| 4 | mesa del ícono con 3: 3 lugares iluminados, 2 libres y centro vino | ✅ |
| 5 | se ven 2 lugares "libre" | ✅ |
| 6 | virtual: dice "hora de Ciudad de México" (la zona de quien mira) | ✅ |
| 7 | zona sin nombre en la lista: usa la última parte ("Europe/Oslo" → "Oslo") | ✅ |
| 8 | plataforma y formato en una sola línea: "LackeyCCG · V5" | ✅ |
| 9 | mesa virtual: dice quién la organiza ("Organiza J1") | ✅ |
| 10 | mesa virtual sin el organizador anotado: no muestra "Organiza" | ✅ |
| 11 | sin sesión (espectador) se ve el Discord | ✅ |
| 12 | sin sesión se ve el renglón de contraseña, oculta con puntitos | ✅ |
| 13 | "Ver" muestra la contraseña y el botón cambia a "Ocultar" | ✅ |
| 14 | "Ocultar" la vuelve a esconder | ✅ |
| 15 | sin sesión no hay botones de editar Discord ni contraseña | ✅ |
| 16 | los botones ya no llevan emojis | ✅ |
| 17 | botón principal "¡Unirme a esta Mesa!" y secundarios Invitar · Calendario; ya no hay "Compartir" | ✅ |
| 18 | el menú de Invitar empieza cerrado | ✅ |
| 19 | al tocar Invitar se abre con "Mensaje por WhatsApp" y "Copiar enlace" | ✅ |
| 20 | el botón avisa a lectores de pantalla que el menú está abierto | ✅ |
| 21 | tocar fuera cierra el menú | ✅ |
| 22 | Escape cierra el menú | ✅ |
| 23 | "Mensaje por WhatsApp" abre WhatsApp con la invitación y cierra el menú | ✅ |
| 24 | en computadora abre WhatsApp Web directo (sin la página que daña los emojis) | ✅ |
| 25 | los emojis y saltos de línea van codificados correctamente | ✅ |
| 26 | las fechas de México, España y Chile usan el mismo formato ("jue, 8 oct") | ✅ |
| 27 | en celular usa api.whatsapp.com (abre la app) | ✅ |
| 28 | "Copiar enlace" copia el enlace directo (aunque el celular tenga menú de compartir) | ✅ |
| 29 | al copiar avisa "Enlace copiado" | ✅ |
| 30 | el tiempo relativo sigue actualizándose (clase rel-time) | ✅ |
| 31 | presencial: dice "hora de Zaragoza" | ✅ |
| 32 | presencial: "Presencial · cada …" en una línea | ✅ |
| 33 | presencial: lugar, ciudad y "Ver mapa" | ✅ |
| 34 | presencial: sin lugares "libre" ni Discord | ✅ |
| 35 | presencial: cupo "1 confirmado" | ✅ |
| 36 | presencial: "Orden de Asientos" visible para todos | ✅ |
| 37 | organizador: "Organizas tú" en la línea de datos | ✅ |
| 38 | organizador: puede editar Discord y contraseña | ✅ |
| 39 | sin errores de JavaScript (tarjetas nuevas) | ✅ |

### 12. Ícono del sitio e instalación en el celular

| # | Caso | Resultado |
|---|---|---|
| 1 | manifest: nombre completo "Elysium: The Eternal Schedule" y corto "Elysium" | ✅ |
| 2 | manifest: desde el ícono abre como app (requisito de Apple para los avisos); el inicio de sesión usa el reenvío de worker.js | ✅ |
| 3 | manifest: empieza y se queda en la carpeta del sitio | ✅ |
| 4 | manifest: íconos 192, 512 y versión recortable, con su tamaño real | ✅ |
| 5 | iconos/apple-touch-icon.png existe y mide 180×180 | ✅ |
| 6 | iconos/favicon-32.png existe y mide 32×32 | ✅ |
| 7 | iconos/favicon.svg es un dibujo válido | ✅ |
| 8 | index.html: enlaza ícono, ícono de iPhone y manifest en el <head> | ✅ |
| 9 | sorteo.html: enlaza ícono, ícono de iPhone y manifest en el <head> | ✅ |
| 10 | estadisticas.html: enlaza ícono, ícono de iPhone y manifest en el <head> | ✅ |
| 11 | sitio servido: todos los archivos del ícono responden (200) | ✅ |

### 13. Mesas privadas: plegadas al final de la lista

| # | Caso | Resultado |
|---|---|---|
| 1 | las públicas van primero por hora y la privada al final (aunque sea antes) | ✅ |
| 2 | plegada: una línea con "Privada", nombre y cupo | ✅ |
| 3 | plegada: no muestra Discord ni botones | ✅ |
| 4 | plegada: avisa a lectores de pantalla que se puede abrir | ✅ |
| 5 | al tocarla se despliega la tarjeta completa | ✅ |
| 6 | desplegada: lleva la etiqueta "Privada" junto al nombre | ✅ |
| 7 | desplegada: cualquiera ve "¡Unirme a esta Mesa!" | ✅ |
| 8 | sin sesión no se ve "Hacer pública" | ✅ |
| 9 | "Ocultar" la vuelve a plegar | ✅ |
| 10 | una persona cualquiera se une a la mesa privada | ✅ |
| 11 | después de unirse la mesa sigue desplegada | ✅ |
| 12 | el organizador ve "Hacer pública" | ✅ |
| 13 | "Hacer pública" quita el dato privada | ✅ |
| 14 | ya pública, vuelve a su lugar por hora | ✅ |
| 15 | "Hacer privada" guarda privada: true y la pliega | ✅ |
| 16 | el formulario de mesa virtual tiene la casilla "Mesa privada" | ✅ |
| 17 | crear con la casilla guarda privada: true | ✅ |
| 18 | al cerrar "Mesa creada", la privada nueva aparece plegada, como la ven todos | ✅ |
| 19 | al volver a abrir el formulario la casilla está desmarcada | ✅ |
| 20 | presencial: la casilla no aparece | ✅ |
| 21 | sin errores de JavaScript (mesas privadas) | ✅ |
| 22 | enlace directo (#mesa-…) a una privada la abre desplegada | ✅ |

### 14. Aparatos: Android, iPhone, iPad, computadora y navegadores dentro de apps

| # | Caso | Resultado |
|---|---|---|
| 1 | Android · Chrome: se reconoce como celular | ✅ |
| 2 | Android · Chrome: WhatsApp por la app | ✅ |
| 3 | Android · Chrome: no confunde navegador dentro de otra app | ✅ |
| 4 | Android · Chrome: nada se sale de la pantalla (412 px) | ✅ |
| 5 | Android · Chrome: al entrar muestra la ventana de Google | ✅ |
| 6 | Android · Chrome: sin errores de JavaScript | ✅ |
| 7 | Android · pantalla chica (360 px): se reconoce como celular | ✅ |
| 8 | Android · pantalla chica (360 px): WhatsApp por la app | ✅ |
| 9 | Android · pantalla chica (360 px): no confunde navegador dentro de otra app | ✅ |
| 10 | Android · pantalla chica (360 px): nada se sale de la pantalla (360 px) | ✅ |
| 11 | Android · pantalla chica (360 px): al entrar muestra la ventana de Google | ✅ |
| 12 | Android · pantalla chica (360 px): sin errores de JavaScript | ✅ |
| 13 | iPhone · Safari: se reconoce como celular | ✅ |
| 14 | iPhone · Safari: WhatsApp por la app | ✅ |
| 15 | iPhone · Safari: no confunde navegador dentro de otra app | ✅ |
| 16 | iPhone · Safari: nada se sale de la pantalla (390 px) | ✅ |
| 17 | iPhone · Safari: al entrar muestra la ventana de Google | ✅ |
| 18 | iPhone · Safari: sin errores de JavaScript | ✅ |
| 19 | iPhone SE (320 px): se reconoce como celular | ✅ |
| 20 | iPhone SE (320 px): WhatsApp por la app | ✅ |
| 21 | iPhone SE (320 px): no confunde navegador dentro de otra app | ✅ |
| 22 | iPhone SE (320 px): nada se sale de la pantalla (320 px) | ✅ |
| 23 | iPhone SE (320 px): al entrar muestra la ventana de Google | ✅ |
| 24 | iPhone SE (320 px): sin errores de JavaScript | ✅ |
| 25 | iPad · Safari (se presenta como Mac): se reconoce como celular | ✅ |
| 26 | iPad · Safari (se presenta como Mac): WhatsApp por la app | ✅ |
| 27 | iPad · Safari (se presenta como Mac): no confunde navegador dentro de otra app | ✅ |
| 28 | iPad · Safari (se presenta como Mac): nada se sale de la pantalla (820 px) | ✅ |
| 29 | iPad · Safari (se presenta como Mac): al entrar muestra la ventana de Google | ✅ |
| 30 | iPad · Safari (se presenta como Mac): sin errores de JavaScript | ✅ |
| 31 | Computadora Windows · Edge/Chrome: se reconoce como computadora | ✅ |
| 32 | Computadora Windows · Edge/Chrome: WhatsApp por WhatsApp Web directo | ✅ |
| 33 | Computadora Windows · Edge/Chrome: no confunde navegador dentro de otra app | ✅ |
| 34 | Computadora Windows · Edge/Chrome: nada se sale de la pantalla (1366 px) | ✅ |
| 35 | Computadora Windows · Edge/Chrome: al entrar muestra la ventana de Google | ✅ |
| 36 | Computadora Windows · Edge/Chrome: sin errores de JavaScript | ✅ |
| 37 | Mac · Safari: se reconoce como computadora | ✅ |
| 38 | Mac · Safari: WhatsApp por WhatsApp Web directo | ✅ |
| 39 | Mac · Safari: no confunde navegador dentro de otra app | ✅ |
| 40 | Mac · Safari: nada se sale de la pantalla (1440 px) | ✅ |
| 41 | Mac · Safari: al entrar muestra la ventana de Google | ✅ |
| 42 | Mac · Safari: sin errores de JavaScript | ✅ |
| 43 | Android · dentro de WhatsApp: se reconoce como celular | ✅ |
| 44 | Android · dentro de WhatsApp: WhatsApp por la app | ✅ |
| 45 | Android · dentro de WhatsApp: detecta navegador dentro de otra app | ✅ |
| 46 | Android · dentro de WhatsApp: nada se sale de la pantalla (412 px) | ✅ |
| 47 | Android · dentro de WhatsApp: al entrar pide abrir en Chrome | ✅ |
| 48 | Android · dentro de WhatsApp: sin errores de JavaScript | ✅ |
| 49 | iPhone · dentro de Instagram: se reconoce como celular | ✅ |
| 50 | iPhone · dentro de Instagram: WhatsApp por la app | ✅ |
| 51 | iPhone · dentro de Instagram: detecta navegador dentro de otra app | ✅ |
| 52 | iPhone · dentro de Instagram: nada se sale de la pantalla (390 px) | ✅ |
| 53 | iPhone · dentro de Instagram: al entrar pide abrir en Safari | ✅ |
| 54 | iPhone · dentro de Instagram: sin errores de JavaScript | ✅ |
| 55 | Android · dentro de Facebook: se reconoce como celular | ✅ |
| 56 | Android · dentro de Facebook: WhatsApp por la app | ✅ |
| 57 | Android · dentro de Facebook: detecta navegador dentro de otra app | ✅ |
| 58 | Android · dentro de Facebook: nada se sale de la pantalla (412 px) | ✅ |
| 59 | Android · dentro de Facebook: al entrar pide abrir en Chrome | ✅ |
| 60 | Android · dentro de Facebook: sin errores de JavaScript | ✅ |
| 61 | copiar enlace: copia el enlace directo a la mesa | ✅ |
| 62 | copiar enlace: si el navegador no deja copiar, lo muestra para copiarlo a mano | ✅ |
| 63 | calendario de Google: enlace con título, fechas y enlace a la mesa | ✅ |
| 64 | archivo de calendario (.ics): formato válido para iPhone y Outlook | ✅ |
| 65 | archivo de calendario: conserva acentos y emojis de las notas | ✅ |
| 66 | el calendario no incluye la contraseña de la partida | ✅ |

### 15. Cloudflare: enlaces de ciudad en GitHub y en dominio propio; qué se publica

| # | Caso | Resultado |
|---|---|---|
| 1 | 404.html tiene la función que calcula a dónde redirigir | ✅ |
| 2 | 404: GitHub, sitio real con ciudad → /Organizador-Vtes/?city=Zaragoza | ✅ |
| 3 | 404: GitHub, sitio de pruebas con ciudad → /Vtes-UAT/?city=Zaragoza | ✅ |
| 4 | 404: GitHub, ciudad con acento y espacio → /Vtes-UAT/?city=Ciudad%20de%20M%C3%A9xico | ✅ |
| 5 | 404: GitHub, ciudad con diagonal final → /Vtes-UAT/?city=Zaragoza | ✅ |
| 6 | 404: GitHub, página que no existe sin ciudad → /Vtes-UAT/ | ✅ |
| 7 | 404: Cloudflare pages.dev con ciudad → /?city=Zaragoza | ✅ |
| 8 | 404: Dominio propio con ciudad → /?city=Zaragoza | ✅ |
| 9 | 404: Dominio propio con www y acento → /?city=M%C3%A1laga | ✅ |
| 10 | 404: Dominio propio, raíz → / | ✅ |
| 11 | 404: ciudad con la marca de la mudanza → /?city=Zaragoza&desde=github | ✅ |
| 12 | 404: sin ciudad con la marca → /?city=no-existe&desde=github | ✅ |
| 13 | 404: otros datos en la dirección no se pasan → /?city=Zaragoza | ✅ |
| 14 | 404: raíz con la marca → /?desde=github | ✅ |
| 15 | el script de publicación de Cloudflare termina sin errores | ✅ |
| 16 | se publican las páginas y archivos del sitio | ✅ |
| 17 | NO se publica la carpeta de pruebas ni archivos internos | ✅ |
| 18 | wrangler.jsonc: publica la carpeta "publicado" y usa 404.html para lo que no existe | ✅ |
| 19 | se publican todos los archivos de js/ | ✅ |

### 16. Mudanza: salto automático a eternalschedule.com y aviso «¿Despertando del Torpor?»

| # | Caso | Resultado |
|---|---|---|
| 1 | destino: principal → https://eternalschedule.com/ | ✅ |
| 2 | destino: sin diagonal final → https://eternalschedule.com/ | ✅ |
| 3 | destino: index.html → https://eternalschedule.com/ | ✅ |
| 4 | destino: enlace a mesa → https://eternalschedule.com/#mesa-abc | ✅ |
| 5 | destino: ciudad → https://eternalschedule.com/Zaragoza | ✅ |
| 6 | destino: ciudad vía 404 (?city=) → https://eternalschedule.com/?city=Zaragoza | ✅ |
| 7 | destino: sorteo con datos → https://eternalschedule.com/sorteo.html?event=p1 | ✅ |
| 8 | destino: estadísticas → https://eternalschedule.com/estadisticas.html | ✅ |
| 9 | destino: sitio de pruebas en GitHub → uat → https://uat.eternalschedule.com/Zaragoza | ✅ |
| 10 | en eternalschedule.com no hace nada (ni franja ni salto) | ✅ |
| 11 | en uat.eternalschedule.com no hace nada (ni franja ni salto) | ✅ |
| 12 | en workers.dev no hace nada (ni franja ni salto) | ✅ |
| 13 | en otro repositorio de GitHub no hace nada (ni franja ni salto) | ✅ |
| 14 | enlace de invitación desde sitio viejo → https://eternalschedule.com/ | ✅ |
| 15 | enlace de invitación desde sitio viejo sin diagonal final → https://eternalschedule.com/ | ✅ |
| 16 | enlace de invitación desde sitio viejo con ciudad → https://eternalschedule.com/ | ✅ |
| 17 | enlace de invitación desde pruebas viejo → https://uat.eternalschedule.com/ | ✅ |
| 18 | enlace de invitación desde eternalschedule.com → https://eternalschedule.com/ | ✅ |
| 19 | enlace de invitación desde eternalschedule.com con ciudad → https://eternalschedule.com/ | ✅ |
| 20 | enlace de invitación desde uat.eternalschedule.com → https://uat.eternalschedule.com/ | ✅ |
| 21 | fecha del salto (adelantada): jueves 8 oct 2026, 15:00 hora de México | ✅ |
| 22 | jueves 8 oct 14:59 (México) todavía no salta | ✅ |
| 23 | jueves 8 oct 15:00 (México) ya salta | ✅ |
| 24 | hoy (ahora mismo) ya salta | ✅ |
| 25 | las 3 páginas cargan la versión nueva de mudanza.js | ✅ |
| 26 | fuera de GitHub NO se pone el contador de visitas | ✅ |
| 27 | el contador de la dirección vieja usa Cloudflare Web Analytics con su token | ✅ |
| 28 | fuera de GitHub la franja no aparece | ✅ |
| 29 | en GitHub aparece la franja "Elysium se mudó a eternalschedule.com" | ✅ |
| 30 | la franja dice la fecha "domingo 11 de octubre" | ✅ |
| 31 | la franja explica entrar con Google una vez y volver a agregar el ícono | ✅ |
| 32 | la franja no tiene botón de cerrar | ✅ |
| 33 | el botón lleva a la misma página en la dirección nueva | ✅ |
| 34 | en el sitio de pruebas de GitHub la franja apunta a uat.eternalschedule.com | ✅ |
| 35 | la franja va arriba de las pestañas | ✅ |
| 36 | con la franja nada se sale de la pantalla (390 px) | ✅ |
| 37 | sin errores de JavaScript (mudanza) | ✅ |
| 38 | el salto agrega la marca: https://eternalschedule.com/ → https://eternalschedule.com/?desde=github | ✅ |
| 39 | el salto agrega la marca: https://eternalschedule.com/#mesa-abc → https://eternalschedule.com/?desde=github#mesa-abc | ✅ |
| 40 | el salto agrega la marca: https://eternalschedule.com/?city=Zaragoza → https://eternalschedule.com/?city=Zaragoza&desde=github | ✅ |
| 41 | el salto agrega la marca: https://eternalschedule.com/sorteo.html?event=p1 → https://eternalschedule.com/sorteo.html?event=p1&desde=github | ✅ |
| 42 | las invitaciones NO llevan la marca | ✅ |
| 43 | sin la marca el aviso Torpor no aparece | ✅ |
| 44 | al llegar con la marca aparece el aviso Torpor | ✅ |
| 45 | título «¿Despertando del Torpor?» | ✅ |
| 46 | dice que Elysium cambió de sede a eternalschedule.com | ✅ |
| 47 | pide actualizar favoritos y volver a agregar a la pantalla de inicio | ✅ |
| 48 | tiene los botones «Cómo agregarla» y «Entendido» | ✅ |
| 49 | la marca se borra de la barra de direcciones | ✅ |
| 50 | el enlace a la mesa (#mesa-v1) se conserva | ✅ |
| 51 | el aviso va arriba de las pestañas | ✅ |
| 52 | con el aviso nada se sale de la pantalla (390 px) | ✅ |
| 53 | si recarga sin cerrarlo, el aviso sigue (aún no lo ha visto) | ✅ |
| 54 | «Entendido» lo cierra | ✅ |
| 55 | ya visto: aunque vuelva a llegar desde la dirección vieja, no sale otra vez | ✅ |
| 56 | sin errores de JavaScript (aviso Torpor) | ✅ |
| 57 | con ciudad (?city=Zaragoza) también aparece el aviso | ✅ |
| 58 | con ciudad, el filtro de ciudad sigue funcionando (pestaña Presencial) | ✅ |
| 59 | con ciudad, la dirección queda limpia (/Zaragoza, sin la marca) | ✅ |
| 60 | sin errores de JavaScript (aviso Torpor con ciudad) | ✅ |
| 61 | llegando al sorteo: la marca se borra de la dirección | ✅ |
| 62 | llegando al sorteo: el aviso queda pendiente para la página principal | ✅ |
| 63 | al pasar después a la página principal, aparece el aviso | ✅ |
| 64 | sin errores de JavaScript (marca en sorteo) | ✅ |
| 65 | iPhone: «Cómo agregarla» abre la guía | ✅ |
| 66 | iPhone: muestra los pasos de iPhone = True y de Android = False | ✅ |
| 67 | iPhone: la guía incluye «Borra el ícono viejo» y entrar con Google | ✅ |
| 68 | iPhone: al abrir la guía el aviso se cierra para siempre | ✅ |
| 69 | iPhone: «Entendido» cierra la guía | ✅ |
| 70 | sin errores de JavaScript (guía en iPhone) | ✅ |
| 71 | Android: «Cómo agregarla» abre la guía | ✅ |
| 72 | Android: muestra los pasos de iPhone = False y de Android = True | ✅ |
| 73 | Android: la guía incluye «Borra el ícono viejo» y entrar con Google | ✅ |
| 74 | Android: al abrir la guía el aviso se cierra para siempre | ✅ |
| 75 | Android: «Entendido» cierra la guía | ✅ |
| 76 | sin errores de JavaScript (guía en Android) | ✅ |
| 77 | computadora: «Cómo agregarla» abre la guía | ✅ |
| 78 | computadora: muestra los pasos de iPhone = True y de Android = True | ✅ |
| 79 | computadora: la guía incluye «Borra el ícono viejo» y entrar con Google | ✅ |
| 80 | computadora: al abrir la guía el aviso se cierra para siempre | ✅ |
| 81 | computadora: «Entendido» cierra la guía | ✅ |
| 82 | sin errores de JavaScript (guía en computadora) | ✅ |

### 17. Botón «Ligas y torneos» (enlace al sitio de ligas del mismo entorno)

| # | Caso | Resultado |
|---|---|---|
| 1 | se ve el botón «Ligas y torneos» | ✅ |
| 2 | el botón pide al menos 44 px de alto para tocarlo fácil | ✅ |
| 3 | va arriba de las pestañas Virtual / Presencial | ✅ |
| 4 | en el sitio de pruebas lleva a uat-ligas.eternalschedule.com (nunca a producción) | ✅ |
| 5 | en el sitio real llevaría a ligas.eternalschedule.com | ✅ |
| 6 | con el botón nada se sale de la pantalla (390 px) | ✅ |
| 7 | sin errores de JavaScript (botón de ligas) | ✅ |

### 18. Modo app desde el ícono e inicio de sesión con Google por nuestro dominio

| # | Caso | Resultado |
|---|---|---|
| 1 | worker.js: /__/auth/handler se reenvía a Firebase con su consulta | ✅ |
| 2 | worker.js: /__/auth/iframe.js también | ✅ |
| 3 | worker.js: las páginas del sitio (/, /Zaragoza) NO se tocan | ✅ |
| 4 | wrangler: usa worker.js y el sitio con binding ASSETS | ✅ |
| 5 | wrangler: el worker corre primero solo en /__/auth/* y /api/* | ✅ |
| 6 | wrangler: reenvía al Firebase de ESTE sitio (vtes-uat) | ✅ |
| 7 | worker.js no se publica como archivo del sitio | ✅ |
| 8 | config: en uat.eternalschedule.com el inicio de sesión pasa por uat.eternalschedule.com | ✅ |
| 9 | config: en eternalschedule.com el inicio de sesión pasa por eternalschedule.com | ✅ |
| 10 | config: en elysium-uat.chubas.workers.dev el inicio de sesión pasa por elysium-uat.chubas.workers.dev | ✅ |
| 11 | config: en xchubasx.github.io el inicio de sesión pasa por vtes-uat.firebaseapp.com | ✅ |
| 12 | config: en localhost el inicio de sesión pasa por vtes-uat.firebaseapp.com | ✅ |
| 13 | en el navegador normal NO se considera modo app | ✅ |
| 14 | abierto desde el ícono SÍ se considera modo app | ✅ |
| 15 | en modo app, «Entrar con Google» va a la página de Google (sin ventanita) | ✅ |
| 16 | al regresar de Google avisa «Sesión iniciada» | ✅ |
| 17 | sin errores de JavaScript (modo app) | ✅ |

### 19. Avisos de mesa en el celular (completa, suplente que entra y aviso previo)

| # | Caso | Resultado |
|---|---|---|
| 1 | servidor: mesa virtual con 5: «¡Mesa completa!» al creador y a los 5 | ✅ |
| 2 | servidor: «¡Mesa completa!» llega una sola vez | ✅ |
| 3 | servidor: si alguien se sale y otro entra, NO se repite «completa» | ✅ |
| 4 | servidor: mesa con 4 (no llena): no hay «completa» | ✅ |
| 5 | servidor: evento presencial con muchos confirmados: no hay «completa» | ✅ |
| 6 | servidor: mesa que ya empezó: no se avisa nada | ✅ |
| 7 | servidor: los que anota otra persona (llave ≠ uid) no cuentan como cuenta propia | ✅ |
| 8 | servidor: jugadores del formato anterior (sin cuenta) cuentan para llenar la mesa | ✅ |
| 9 | servidor: a 29 min con 4 jugadores: aviso de 30 min (no el de 15 todavía) | ✅ |
| 10 | servidor: a 14 min: aviso de 15 min y no se repite el de 30 | ✅ |
| 11 | servidor: cada aviso previo llega una sola vez | ✅ |
| 12 | servidor: con 3 jugadores NO hay aviso previo para nadie (ni el creador) | ✅ |
| 13 | servidor: a 2 horas no hay aviso previo todavía | ✅ |
| 14 | servidor: quien entra después del aviso de 30 min lo recibe solo él | ✅ |
| 15 | servidor: si cambian la hora de la mesa, el aviso previo vuelve a salir | ✅ |
| 16 | servidor: eventos presenciales: ningún aviso (ni previo ni nada) | ✅ |
| 17 | servidor: los suplentes no reciben «completa» | ✅ |
| 18 | servidor: se recuerda quiénes son suplentes | ✅ |
| 19 | servidor: cuando un suplente sube a jugador: «¡Entraste a la mesa!» solo a él | ✅ |
| 20 | servidor: «Ocupas el lugar de Jugador2» | ✅ |
| 21 | servidor: al subir el suplente no se repite «completa» | ✅ |
| 22 | servidor: «¡Entraste a la mesa!» no se repite | ✅ |
| 23 | servidor: aviso previo: los suplentes no lo reciben | ✅ |
| 24 | servidor: las mesas que ya no existen se borran de avisosEnviados | ✅ |
| 25 | servidor: comparación estable sin importar el orden | ✅ |
| 26 | servidor: texto «completa»: nombre, «hoy 19:00 (Méx)» y «Ya están los 5» | ✅ |
| 27 | servidor: en España la hora sale en hora de España | ✅ |
| 28 | servidor: texto «entraste»: «Ocupas el lugar de Toni (eras suplente)» | ✅ |
| 29 | servidor: texto previo: «En 30 minutos empieza tu mesa» con plataforma y «4 de 5 jugadores» | ✅ |
| 30 | servidor: si el aviso sale tarde dice los minutos reales («En 12 minutos») | ✅ |
| 31 | servidor: «mañana» cuando es al día siguiente | ✅ |
| 32 | servidor: aviso previo de 30 min: solo a los aparatos que eligieron 30 | ✅ |
| 33 | servidor: «completa»: a todos los aparatos de la persona | ✅ |
| 34 | servidor: persona sin avisos activados: no se le manda nada | ✅ |
| 35 | servidor: al tocar el aviso se abre la mesa (#mesa-…) | ✅ |
| 36 | servidor: los aparatos que ya no existen se borran de avisos/ | ✅ |
| 37 | servidor: Estadísticas: personas, aparatos, tipo y 15/30 | ✅ |
| 38 | servidor: Estadísticas: los totales no llevan uid, token ni nombres | ✅ |
| 39 | wrangler: cron cada 3 minutos | ✅ |
| 40 | wrangler: el worker atiende /api/* (aviso de prueba) | ✅ |
| 41 | wrangler: base de datos y llave del MISMO proyecto que config.js (vtes-uat) | ✅ |
| 42 | wrangler: la cuenta de servicio NO está en el archivo (es secreto de Cloudflare) | ✅ |
| 43 | wrangler: los avisos abren el sitio correcto (pruebas → uat) | ✅ |
| 44 | avisos-servidor.js no se publica como archivo del sitio | ✅ |
| 45 | service worker: usa config.js y la misma versión de Firebase que la página (9.23.0) | ✅ |
| 46 | service worker: atiende el toque ANTES que Firebase (abre la mesa aunque Elysium ya esté abierto) | ✅ |
| 47 | servidor: el aviso lleva el enlace y la mesa en sus datos | ✅ |
| 48 | la página carga firebase-messaging-compat de la misma versión | ✅ |
| 49 | worker: /api/aviso-prueba solo acepta POST | ✅ |
| 50 | worker: sin el secreto configurado responde «falta la cuenta de servicio» (503) | ✅ |
| 51 | worker: las páginas del sitio siguen igual | ✅ |
| 52 | worker: tiene la tarea programada (scheduled) | ✅ |
| 53 | sin sesión no aparece el botón «Avisos» | ✅ |
| 54 | con sesión aparece «🔕 Avisos» junto a «Cerrar sesión» | ✅ |
| 55 | al unirse aparece «🔔 ¿Te avisamos?» | ✅ |
| 56 | la ventana explica los 3 avisos y la regla de «al menos 4» | ✅ |
| 57 | 30 minutos viene elegido | ✅ |
| 58 | «No guardamos tu correo ni tu número» | ✅ |
| 59 | «Activar avisos» pide permiso al navegador | ✅ |
| 60 | se guarda el aparato con su token, 15 min y zona horaria | ✅ |
| 61 | no se guarda correo ni teléfono (solo token, minutos, zona, tipo de aparato y fecha) | ✅ |
| 62 | computadora: tipo de aparato «pc» | ✅ |
| 63 | usa la llave pública de config.js y el service worker firebase-messaging-sw.js | ✅ |
| 64 | avisa «Avisos activados (15 min antes)» y la barra cambia a «🔔 Avisos» | ✅ |
| 65 | la ventana se cierra | ✅ |
| 66 | menú: «Avisos en este celular» · ACTIVADOS | ✅ |
| 67 | menú: cambiar a 30 minutos se guarda de inmediato | ✅ |
| 68 | aviso de prueba: lo pide al servidor (/api/aviso-prueba) con la sesión | ✅ |
| 69 | aviso de prueba: avisa que ya se envió | ✅ |
| 70 | con Elysium abierto, el aviso sale como mensaje en la página | ✅ |
| 71 | al tocar el aviso con Elysium abierto, se va a la mesa (#mesa-m1) | ✅ |
| 72 | «Desactivar» borra el aparato y su token | ✅ |
| 73 | después de desactivar la barra dice «🔕 Avisos» | ✅ |
| 74 | la ventana «¿Te avisamos?» sale una sola vez por aparato | ✅ |
| 75 | desde el menú también se activan | ✅ |
| 76 | al cerrar sesión se borran los avisos de esa cuenta en este aparato | ✅ |
| 77 | sin errores de JavaScript (avisos en computadora) | ✅ |
| 78 | evento presencial: al confirmar asistencia NO aparece «¿Te avisamos?» | ✅ |
| 79 | evento presencial: al crearlo NO aparece «¿Te avisamos?» | ✅ |
| 80 | mesa virtual: al crearla SÍ aparece «¿Te avisamos?» y dice «mesas virtuales» | ✅ |
| 81 | al volver: «🔔 Avisos» (sigue activado en este aparato) | ✅ |
| 82 | al volver: si el token cambió se actualiza | ✅ |
| 83 | al volver: los aparatos activados antes guardan su tipo («Sin dato» se completa solo) | ✅ |
| 84 | al volver: el menú recuerda 15 minutos | ✅ |
| 85 | si no da permiso: explica cómo activarlo (candado → Notificaciones) | ✅ |
| 86 | si no da permiso: no se guarda nada | ✅ |
| 87 | iPhone en Safari: «Activar avisos» muestra la guía «En iPhone, primero instala Elysium» | ✅ |
| 88 | la guía tiene los 4 pasos (Compartir, Agregar a pantalla de inicio, abrir desde el ícono, Activar avisos) | ✅ |
| 89 | la guía dice quitar el ícono viejo y que necesita iOS 16.4 | ✅ |
| 90 | iPhone en Safari: NO pide permiso (no funcionaría) | ✅ |
| 91 | sin errores de JavaScript (iPhone) | ✅ |
| 92 | iPhone desde el ícono: pide permiso y se activan como en Android | ✅ |
| 93 | iPhone: tipo de aparato «iphone» | ✅ |
| 94 | iPhone viejo (antes de iOS 16.4): sugiere usar «Calendario» | ✅ |
| 95 | computadora con navegador sin avisos: la ventana no se ofrece | ✅ |
| 96 | sin la llave pública en config.js la ventana no aparece | ✅ |

### 20. Sin botón «Juez de reglas» (juez desactivado)

| # | Caso | Resultado |
|---|---|---|
| 1 | no hay botón del juez | ✅ |
| 2 | ningún enlace lleva al juez | ✅ |
| 3 | el botón de Ligas sigue visible | ✅ |
| 4 | nada se sale de la pantalla (390 px) | ✅ |
| 5 | sin errores de JavaScript (portada sin juez) | ✅ |

### 21. Meia Lua como plataforma

| # | Caso | Resultado |
|---|---|---|
| 1 | la plataforma se llama "Meia Lua", no "Succubus Club" | ✅ |
| 2 | Jyhad dice "Jyhad (puntúa)" en la línea de datos | ✅ |
| 3 | Meia Lua: sin formato ni contraseña de partida | ✅ |
| 4 | Meia Lua: Discord se queda, visible para todos | ✅ |
| 5 | pública sin enlace: invita a buscarla en el lobby | ✅ |
| 6 | el lobby abre en otra pestaña y sin pasar datos | ✅ |
| 7 | privada con enlace: quien mira ve el aviso, no el enlace | ✅ |
| 8 | el enlace de invitación no aparece en la página de quien mira | ✅ |
| 9 | Lackey sigue igual: LackeyCCG · V5, Discord y contraseña | ✅ |
| 10 | el enlace de invitación tampoco sale en la tarjeta de otra mesa | ✅ |
| 11 | una cuenta que no está anotada tampoco ve el enlace | ✅ |
| 12 | quien no es organizador no ve "Agregar" ni "Editar" enlace | ✅ |
| 13 | quien está anotado ve "Abrir mesa en Meia Lua" | ✅ |
| 14 | el botón lleva al enlace de la mesa y abre en otra pestaña | ✅ |
| 15 | WhatsApp dice "Meia Lua · Jyhad (puntúa)" y el enlace directo a la mesa de Elysium | ✅ |
| 16 | WhatsApp no lleva el enlace de invitación de Meia Lua | ✅ |
| 17 | el calendario dice la plataforma y el tipo | ✅ |
| 18 | el calendario no lleva el enlace de invitación | ✅ |
| 19 | el organizador ve el enlace y "Editar enlace de invitación" | ✅ |
| 20 | sin enlace, el organizador ve "Agregar enlace de invitación" | ✅ |
| 21 | un enlace que no es de Meia Lua se rechaza dentro de la ventana | ✅ |
| 22 | un enlace de Meia Lua válido se guarda | ✅ |
| 23 | dejarlo vacío quita el enlace (no guarda texto vacío) | ✅ |
| 24 | también se puede agregar a una mesa que no lo tenía | ✅ |
| 25 | la lista de plataformas incluye Meia Lua | ✅ |
| 26 | con LackeyCCG: formato y contraseña visibles, campos de Meia Lua escondidos | ✅ |
| 27 | con Meia Lua: tipo y acceso visibles; formato y contraseña escondidos | ✅ |
| 28 | con Meia Lua: Discord sigue disponible | ✅ |
| 29 | el tipo empieza en Casual y el acceso en Pública, sin campo de enlace | ✅ |
| 30 | al elegir Privada aparece el campo del enlace | ✅ |
| 31 | al volver a Pública se esconde | ✅ |
| 32 | crear con un enlace que no es de Meia Lua muestra el error y no crea la mesa | ✅ |
| 33 | crear Jyhad privada guarda plataforma, tipo, enlace y Discord | ✅ |
| 34 | con Meia Lua no se guardan formato ni contraseña de partida | ✅ |
| 35 | la ficha de estadísticas no lleva el enlace ni formato | ✅ |
| 36 | la ventana "Mesa creada" nombra la plataforma Meia Lua | ✅ |
| 37 | al volver a abrir el formulario queda Meia Lua, Casual y Pública, sin enlace | ✅ |
| 38 | crear Casual pública guarda tipo casual y ningún enlace | ✅ |
| 39 | el enlace es opcional: se puede crear sin él | ✅ |
| 40 | al volver a LackeyCCG reaparecen formato y contraseña | ✅ |
| 41 | crear con Lackey guarda formato y contraseña, y nada de Meia Lua | ✅ |
| 42 | "Abrir otra mesa a esta hora" copia Meia Lua y Jyhad | ✅ |
| 43 | y no copia el enlace de invitación (queda Pública y vacío) | ✅ |
| 44 | con LackeyCCG no se ve ningún texto de ayuda de Meia Lua | ✅ |
| 45 | con Meia Lua se ve la recomendación de Privada y los 15 minutos | ✅ |
| 46 | el aviso de 3 días no se ve mientras la mesa es Pública | ✅ |
| 47 | al elegir Privada se ve que el enlace dura 3 días y cómo resolverlo | ✅ |
| 48 | los textos de ayuda caben en pantalla de 390 px sin desplazamiento horizontal | ✅ |
| 49 | el botón de la tarjeta se llama justo "Editar enlace de invitación" (como dice el aviso) | ✅ |
| 50 | "Acerca de" lista Meia Lua entre las plataformas de las mesas virtuales | ✅ |
| 51 | "Acerca de" explica Casual/Jyhad, enlace de 3 días y los 15 minutos de las públicas | ✅ |
| 52 | "Acerca de" no cuela la frase opcional de sitio independiente | ✅ |
| 53 | sin errores de JavaScript (Meia Lua) | ✅ |

### 22. Succubus Club: enlace a la sala

| # | Caso | Resultado |
|---|---|---|
| 1 | sin sesión: no hay botón y se explica que aparece al anotarse | ✅ |
| 2 | sin sesión: el enlace no está en la tarjeta | ✅ |
| 3 | con sesión sin anotarse: tampoco hay botón | ✅ |
| 4 | anotado: botón "Jugar en Succubus Club" con el nombre de la mesa sin acentos ni signos | ✅ |
| 5 | el botón abre en otra pestaña y sin acceso a Elysium | ✅ |
| 6 | se muestra el nombre de la sala | ✅ |
| 7 | se explica que el primero crea la sala | ✅ |
| 8 | con contraseña: pide usar la misma en Succubus y la contraseña sigue | ✅ |
| 9 | sin contraseña: no aparece ese aviso | ✅ |
| 10 | nombre sin letras ni números: no se ofrece botón | ✅ |
| 11 | las mesas de LackeyCCG no cambian | ✅ |
| 12 | el calendario no lleva el enlace de la sala | ✅ |
| 13 | el organizador ve el botón | ✅ |
| 14 | sin errores de JavaScript (Succubus, computadora) | ✅ |
| 15 | celular: dice "Se juega desde computadora" y no hay botón de jugar | ✅ |
| 16 | celular: "Copiar enlace" copia el enlace de la sala | ✅ |
| 17 | celular: "Compartir enlace" comparte el mismo enlace | ✅ |
| 18 | celular: la página no se desplaza a lo ancho | ✅ |
| 19 | sin errores de JavaScript (Succubus, celular) | ✅ |

### 23. Link de mapa y WhatsApp (presenciales)

| # | Caso | Resultado |
|---|---|---|
| 1 | acepta links de Google Maps y los cortos del botón Compartir (maps.app.goo.gl, share.google, g.co/kgs, g.page) | ✅ |
| 2 | rechaza búsquedas de Google, http, otros sitios, texto, vacío y links de más de 300 caracteres | ✅ |
| 3 | con link de Maps: la invitación lo incluye | ✅ |
| 4 | con búsqueda de Google: la invitación sale completa pero sin ese link | ✅ |
| 5 | sin mapa: la invitación sale completa | ✅ |
| 6 | tarjeta con link de Maps: muestra "Ver mapa" | ✅ |
| 7 | tarjeta con búsqueda: dice "Link de mapa no válido" y no enlaza a Google | ✅ |
| 8 | calendario: no incluye el link malo | ✅ |
| 9 | editar con una búsqueda de Google: se rechaza con la explicación de Compartir | ✅ |
| 10 | sin errores de JavaScript (mapa y WhatsApp) | ✅ |
