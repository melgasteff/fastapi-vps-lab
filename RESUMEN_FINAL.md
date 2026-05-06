# Resumen final

## Qué construí
Construí una API con FastAPI desplegada en un VPS Ubuntu, organizada con una estructura modular que separa la lógica en servicios independientes
El proyecto consume tres APIs externas: JSONPlaceholder, REST Countries y Open-Meteo

## Qué aprendí
Aprendí a preparar un servidor desde cero: conectarme por SSH, actualizar el sistema, instalar dependencias, crear un entorno virtual y desplegar una aplicación FastAPI en un entorno real
También comprendí cómo funcionan los servicios en Linux con systemd, la diferencia entre desarrollo local y ejecución en servidor, y cómo configurar un firewall básico con UFW

## Qué documentación leí
Leí documentación sobre Claude Code, SSH, VPS, Python, FastAPI, Uvicorn, HTTPX y systemd.
También revisé la documentación de las APIs públicas JSONPlaceholder, REST Countries y Open-Meteo para entender sus endpoints y el formato de sus respuestas

## Cómo usé Claude Code
Utilicé Claude Code dentro del VPS como asistente para generar la estructura del proyecto y el código de cada archivo. 
El flujo fue el siguiente: primero le pedí un plan antes de escribir código, lo revisé y pedí ajustes, y recién entonces acepté que generara los archivos. 
Usé tambien al momento de crear los nuevos endpoints de la tarea  y para hacer las pruebas con curl, luego de que yo haya probado cada uno en el navegador.
Cada uno de los cambios fué previamente revisado y pasó por las modificaciones cuando fué necesario.
Para la documentación, lo utilicé tambien al pedirle que refactorice las imagenes de la carpeta evidencias y que agregara las referencias al archivo readme.md

## Qué errores tuve
El principal error fue al intentar instalar Claude Code en el VPS: el proceso fue interrumpido por falta de memoria RAM. Tuve dificultades tambien al momento de crear un nuevo usuario en el servidor debido a que no sabía como vincular el código ssh al nuevo usuario para no tener que ingresarlo cada vez que me conectaba al servidor.

## Cómo resolví los errores
El error de memoria lo resolví creando un archivo swap de 2GB en el VPS:
```bash
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```
Esto permitió completar la instalación de Claude Code exitosamente.

El problema del nuevo usuario lo resolví siguiendo estos pasos:
1. Conectarme como root al VPS
2. Habilitar autenticación por contraseña en `/etc/ssh/sshd_config`
3. Crear el usuario con `adduser steff`
4. Darle permisos sudo con `usermod -aG sudo steff`
5. Copiar la clave SSH con `ssh-copy-id steff@<IP_DEL_SERVIDOR>`
6. Reiniciar el VPS


## Qué endpoints funcionan
Todos los endpoints responden correctamente con status 200:

- GET /
- GET /health
- GET /student
- GET /echo/{text}
- GET /calculator/sum?a=&b=
- GET /external/posts
- GET /external/posts/{post_id}
- GET /external/todo/{todo_id}
- GET /external/country/{name}
- GET /external/weather/asuncion

## Qué APIs externas usé
- **JSONPlaceholder** — para obtener posts y todos de prueba
- **REST Countries** — para obtener información de países por nombre
- **Open-Meteo** — para obtener el clima actual de Asunción, Paraguay

Todas fueron consumidas de forma asíncrona con HTTPX desde los servicios en 
`app/services/`.

## Qué haría diferente en una versión profesional
- Agregaría autenticación
- Separaría configuraciones por entorno (development, production)
- Usaría Nginx como reverse proxy delante de Uvicorn
- Usaría variables de entorno reales en lugar de valores por defecto en el código

## Qué dudas me quedaron
- Cómo gestionar despliegues en producción a mayor escala
- Cómo optimizar recursos en VPS con poca RAM
- Cómo integrar Claude Code de forma segura en equipos de trabajo
