# 1.1 Claude Code
Claude Code es un asistente de programación impulsado por inteligencia artificial que funciona como un sistema agente, que puede actuar con cierto grado de autonomía para alcanzar objetivos, en lugar de limitarse a responder una instrucción a la vez. Integrado en la terminal, se convierte en una herramienta interactiva que permite trabajar directamente sobre el proyecto sin necesidad de alternar constantemente entre el navegador y el editor.

Dentro de un proyecto Claude Code puede realizar diversas tareas como generar código, refactorizar, explicar funciones, escribir tests, configurar entornos y automatizar procesos repetitivos. Además, es capaz de analizar errores y sugerir posibles soluciones, lo que agiliza significativamente el flujo de desarrollo.

Sin embargo, no es recomendable aceptar sus cambios de forma automática. A pesar de su capacidad, puede generar código incorrecto, inseguro o que no se ajuste a los requerimientos del proyecto. Asimismo, permitirle ejecutar comandos sin supervisión implica riesgos importantes, como la eliminación accidental de archivos, la ejecución de scripts peligrosos, la exposición de datos sensibles o modificaciones no deseadas en el entorno de trabajo.

## Mini Tarea Aislada
Claude Code creó/modificó estos archivos:
- README.md

Mi revisión:
- El contenido está correcto porque cumple con la indicación dada. En el archivo se explica brevemente el proyecto, Claude logró inferir el contexto del proyecto de manera autónoma
- Cambiaría o mejoraría la sección "Propósito" para que refleje los objetivos reales del proyecto o el desafío técnico específico, eliminando cualquier suposición que la IA haya hecho sobre el nombre del proyecto principal si este fuera incorrecto.
Véase evidencias/Mini tarea 1 - Crear readme.png

# 1.2 VPS y SHH

Un VPS (Virtual Private Server) es un servidor virtual que funciona dentro de una máquina física, pero como un entorno independiente con su propio sistema operativo, recursos y configuración, para gestionar este servidor de forma remota se usa el protocolo SSH (Secure Shell)que es una interfaz de linea de comandos remota que permite conectarse de forma segura a ese servidor para ejecutar comandos, hacer cambios y administrar servicios

La administración del sistema se diferencia principalmente por el nivel de privilegios, el usuario root, es un superusuario con privilegios administrativos totales, capaz de modificar cualquier archivo o configuración del sistema mientras que un usuario normal tiene permisos limitados a su propio directorio y no puede realizar cambios globales a menos que utilice herramientas como sudo. Para reforzar la seguridad, se utilizan claves SSH, un método de autenticación basado en criptografía que utiliza un par de claves: una pública que se coloca en el servidor y una privada que mantiene el usuario, esto permite conectarse sin contraseña de forma más segura.

Es importante tener en cuenta que exponer puertos públicos (como el 22 para SSH o el 80 para web) hace que el servidor sea visible y accesible para toda internet, incluyendo bots y atacantes, lo que aumenta el riesgo de ataques como accesos no autorizados o explotación de vulnerabilidades. Abrir el puerto 8000 temporalmente significa configurar el firewall del VPS (como ufw) para permitir tráfico entrante a través de ese puerto específico. Que esta apertura sea temporal, implica que el puerto debe cerrarse inmediatamente después de la prueba para reducir la superficie de ataque del servidor.

## Mini tarea aislada
Véase en evidencias/Mini tarea 2 - Activar venv pt1.png
Véase en evidencias/Mini tarea 2 - Activar venv pt2.png
Véase en evidencias/Mini tarea 2 - conexión SSH.png

# 1.3 Python, entornos virtuales y pip
Python es un lenguaje de programación interpretado de alto nivel que destaca por su legibilidad y versatilidad, siendo utilizado tanto para desarrollo web como para ciencia de datos. Para gestionar las librerías externas que este lenguaje requiere, se utiliza pip, que es el instalador estándar de paquetes encargado de descargar y administrar dependencias adicionales que no vienen incluidas en la instalación base de Python.

Para trabajar de manera segura, se utilizan los entornos virtuales, que son espacios aislados dentro de un proyecto que permiten instalar versiones específicas de librerías sin afectar al resto del sistema. Evitar la instalación global es fundamental para prevenir conflictos de versiones entre diferentes aplicaciones y mantener la integridad del sistema operativo, asegurando que cada proyecto funcione de forma independiente y controlada.

La gestión de estas dependencias se consolida en el archivo requirements.txt. Este documento sirve como un registro de todas las librerías y versiones exactas necesarias para que el proyecto se ejecute correctamente. Al utilizar este archivo, otros desarrolladores o sistemas de despliegue pueden recrear el entorno de trabajo de manera idéntica y rápida, garantizando que el software sea portable y fácil de instalar en cualquier máquina.

## Mini tarea aislada
En el archivo requirements.txt se registra el conjunto completo de dependencias con sus versiones fijas exactas, con el objetivo de asegurar que cualquier persona que descargue el proyecto pueda reproducir el mismo entorno funcional que el desarrollador original. En este caso, se listan cinco librerías: la que se instaló manualmente, requests, utilizada para realizar peticiones HTTP, y otras cuatro librerías adicionales que corresponden a sus dependencias transitivas.
Véase en evidencias/Mini tarea 3 - documentacion.png
Véase en evicencias/Mini tarea 3 - instalar FastApi y Uvicorn.png

# 1.4 FastApi
FastAPI es un framework web moderno y de alto rendimiento para construir APIs con Python 3.8+, basado en anotaciones de tipo estándar que se destaca por su velocidad y eficiencia. Dentro de este framework, un endpoint es una ruta específica asociada a un método HTTP que define una acción en la API, siendo el punto de interacción entre cliente y servidor. Por ejemplo, el método HTTP GET que se utiliza para obtener datos desde el servidor, como cuando se accede a una página web desde el navegador.

Además, FastAPI permite manejar datos dinámicos mediante parámetros. Los path parameters son variables incluidas directamente en la URL (por ejemplo, /items/{id}), lo que permite identificar recursos específicos. En cambio, los query parameters son opcionales y se agregan después del signo ? en la URL, generalmente para filtrar o modificar los resultados (por ejemplo, ?limit=10). Estos mecanismos hacen que las APIs sean más flexibles y adaptables a diferentes necesidades.

Por otro lado, FastAPI incluye automáticamente herramientas como Swagger UI, una interfaz interactiva que permite visualizar y probar los endpoints desde el navegador. Esto es posible porque el framework genera documentación automática utilizando estándares como OpenAPI y JSON Schema, aprovechando las anotaciones de tipo de Python. De esta manera, la documentación se mantiene siempre actualizada y alineada con el código, sin necesidad de escribirla manualmente.

## Mini tarea aislada
Véase en evidencias/Mini tarea 4 - mini_api.png

# 1.5 Uvicorn
Es una implementación de servidor web de alto rendimiento para Python, diseñada para ser rápida y ligera.Implementa el estándar ASGI (Asynchronous Server Gateway Interface), que es el sucesor de WSGI y define una interfaz entre servidores, frameworks y aplicaciones, permitiendo trabajar con programación asíncrona y soportar protocolos modernos.

En este contexto, FastAPI necesita un servidor como Uvicorn porque es un framework que solo define la lógica de la aplicación (rutas, validaciones, respuestas), pero no puede por sí mismo gestionar conexiones de red. Uvicorn actúa como intermediario: recibe las solicitudes HTTP de los clientes y las traduce al formato ASGI para que FastAPI pueda procesarlas y devolver una respuesta.

Por otro lado la opción --reload en Uvicorn activa la recarga automática del servidor cada vez que se detectan cambios en el código, lo cual es útil en desarrollo, mientras que sin esta opción el servidor no se reinicia automáticamente. Sin embargo --reload no debe usarse en producción porque consume más recursos al monitorear archivos constantemente y puede afectar la estabilidad del servicio al reiniciarse inesperadamente, lo que impacta negativamente en el rendimiento y la disponibilidad

## Mini tarea aisalada
El comando uvicorn mini_api:app --reload activa el modo de recarga automática.Uvicorn monitoriza constantemente todos los archivos .py y Cada vez que se guarda un cambio, el servidor se reinicia automáticamente. Se usa para desarrollo
El comando uvicorn mini_api:app --host 0.0.0.0 --port 8000 configura la accesibilidad externa, prioriza la conectividad, permitiendo que la API sea accesible desde internet o una red local al vincularla a todas las IPs del sistema. Este es el modo red

# 1.6 HTTPX
HTTPX es una librería moderna de Python utilizada para interactuar con otros servicios a través de la red. Su principal ventaja es que permite realizar peticiones de forma asíncrona, lo que es vital para que las APIs modernas no se bloqueen mientras esperan datos de una API externa. Al consumir servicios externos, una aplicación puede enriquecerse con información de terceros, convirtiéndose en un intermediario eficiente entre el usuario y otros proveedores de datos.

Toda interacción se basa en la petición HTTP, un mensaje estructurado que viaja hacia el servidor remoto. Para garantizar que la aplicación sea robusta, es obligatorio configurar un timeout, que actúa como un límite de tiempo para la respuesta. Sin este límite, un servidor lento podría dejar la aplicación inoperativa al consumir todos sus recursos esperando una contestación que quizás nunca llegue.

El éxito o fracaso de estas interacciones se comunica mediante los status codes.El status 200 OK significa éxito total, mientras que los errores se dividen en dos grandes grupos: los 404 Not Found, cuando el servidor no pudo encontrar el recurso solicitado, y los 500 Internal Server Error, cuando servidor encontró una condición inesperada que le impidió completar la solicitud. 

## Mini tarea aislada
Los datos recibidos al ejecutar el script corresponden a una respuesta HTTP completa.
-Código de estado 200: Es la confirmación técnica de que la petición fue exitosa (OK). Indica que el servidor remoto procesó la solicitud, encontró el recurso y lo envió de vuelta.
-Cuerpo de la respuesta (JSON): Se recibió un paquete de datos en formato JSON que representa una publicación específica con los campos: userId, id, title y body.

# 1.7 APIs públicas de prueba
JSONPlaceholder ofrece datos ficticios de recursos como publicaciones, comentarios, álbumes y perfiles de usuarios para pruebas de desarrollo. REST Countries proporciona información geográfica y política real, incluyendo banderas, monedas e idiomas de todos los países. Open-Meteo se especializa en datos meteorológicos, ofreciendo pronósticos de temperatura, viento y precipitaciones basados en modelos científicos.

Ninguna de estas tres APIs requiere actualmente una API key, lo que permite su uso inmediato para pruebas sin necesidad de registro. Para el proyecto actual, el endpoint a consumir es /posts/1 del servicio JSONPlaceholder, accesible a través de la URL base https://jsonplaceholder.typicode.com, el cual devuelve la información de una publicación específica en formato JSON.

## Mini tarea aislada 
Véase en evidencias/Mini tarea 7- cURL.png

# 1.8 Systemd
systemd es un sistema de inicialización y gestor de servicios en Linux encargado de arrancar el sistema operativo y administrar procesos en segundo plano. Dentro de este sistema, un archivo .service define cómo se ejecuta y controla una aplicación como servicio. Además, configuraciones como Restart=always permiten que el servicio se reinicie automáticamente si se detiene, asegurando mayor disponibilidad.

Para gestionar estos servicios se utilizan comandos como systemctl start, que inicia el servicio; systemctl enable, que lo configura para ejecutarse automáticamente al iniciar el sistema; y systemctl status, que permite verificar su estado y funcionamiento. Estas herramientas facilitan el control y monitoreo de aplicaciones en servidores.

Utilizar un servicio gestionado por systemd es más robusto que ejecutar aplicaciones manualmente en una terminal (por ejemplo, con Uvicorn), ya que permite que el proceso se mantenga activo en segundo plano, se reinicie automáticamente ante fallos y no dependa de una sesión abierta, lo que mejora la estabilidad y confiabilidad del sistema.

## Mini tarea aislada
El comando systemctl --version permitió verificar que el sistema utiliza systemd 255 en Ubuntu, La salida muestra las librerías con las que fue compilado indicadas con +, destacando soporte para seguridad y cifrado como SELinux, AppArmor, y OpenSSL.

Al listar los servicios activos con systemctl list-units --type=service --state=running | head, se observaron varios servicios importantes en ejecución. Entre ellos, apache2.service, que corresponde al servidor web Apache, cron.service, encargado de la ejecución de tareas programadas, y dbus.service, que permite la comunicación entre procesos del sistema. También aparecen servicios como bluetooth.service para la gestión de dispositivos Bluetooth, avahi-daemon.service para descubrimiento de servicios en red local, y cups.service junto con cups-browsed.service, relacionados con la gestión de impresoras.
