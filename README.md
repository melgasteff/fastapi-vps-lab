# FastAPI VPS Lab

Backend minimalista construido con FastAPI que consume tres APIs externas públicas. Sin base de datos, sin Docker.

## Stack

- **Python 3.11+**
- **FastAPI** — framework web
- **httpx** — cliente HTTP async con timeout
- **uvicorn** — servidor ASGI
- **python-dotenv** — variables de entorno

---

## Instalación

```bash
git clone <repo-url>
cd fastapi-vps-lab

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
```

---

## Variables de entorno

| Variable   | Default           | Descripción              |
|------------|-------------------|--------------------------|
| `APP_NAME` | `FastAPI VPS Lab` | Nombre de la aplicación  |
| `DEBUG`    | `false`           | Modo debug de FastAPI    |

---

## Ejecución local

```bash
source venv/bin/activate
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

La API queda disponible en `http://127.0.0.1:8000`.  
Documentación interactiva: `http://127.0.0.1:8000/docs`

---

## Ejecución en VPS

### Opción A — Proceso directo (pruebas)

```bash
source venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Opción B — Servicio systemd (producción)

Crear el archivo de servicio:

```bash
sudo nano /etc/systemd/system/fastapi-vps-lab.service
```

Contenido:

```ini
[Unit]
Description=FastAPI VPS Lab
After=network.target

[Service]
User=www-data
WorkingDirectory=/home/steff/projects/fastapi-vps-lab
ExecStart=/home/steff/projects/fastapi-vps-lab/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=on-failure
EnvironmentFile=/home/steff/projects/fastapi-vps-lab/.env

[Install]
WantedBy=multi-user.target
```

Activar y arrancar:

```bash
sudo systemctl daemon-reload
sudo systemctl enable fastapi-vps-lab
sudo systemctl start fastapi-vps-lab
sudo systemctl status fastapi-vps-lab
```

---

## Endpoints

| Método | Ruta                          | Descripción                        |
|--------|-------------------------------|------------------------------------|
| GET    | `/`                           | Mensaje de bienvenida              |
| GET    | `/health`                     | Estado del servicio                |
| GET    | `/external/posts`             | Lista todos los posts              |
| GET    | `/external/posts/{post_id}`   | Post por ID                        |
| GET    | `/external/country/{name}`    | Datos de un país por nombre        |
| GET    | `/external/weather/asuncion`  | Clima actual en Asunción, Paraguay |

---

## Ejemplos con curl

**Estado del servicio**
```bash
curl http://localhost:8000/health
```
```json
{"status": "ok"}
```

**Listar posts**
```bash
curl http://localhost:8000/external/posts
```

**Post por ID**
```bash
curl http://localhost:8000/external/posts/1
```
```json
{
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere repellat provident...",
  "body": "quia et suscipit..."
}
```

**País por nombre**
```bash
curl http://localhost:8000/external/country/paraguay
```
```json
{
  "name": "Paraguay",
  "official_name": "Republic of Paraguay",
  "capital": "Asunción",
  "region": "Americas",
  "subregion": "South America",
  "population": 6109644,
  "flag": "🇵🇾",
  "languages": ["Guaraní", "Spanish"]
}
```

**Clima en Asunción**
```bash
curl http://localhost:8000/external/weather/asuncion
```
```json
{
  "city": "Asunción",
  "latitude": -25.2867,
  "longitude": -57.6477,
  "temperature_c": 24.5,
  "windspeed_kmh": 9.6,
  "weathercode": 0,
  "time": "2026-05-05T01:00"
}
```

---

## APIs externas utilizadas

| API | URL base | Uso |
|-----|----------|-----|
| JSONPlaceholder | `https://jsonplaceholder.typicode.com` | Posts de prueba |
| REST Countries v3.1 | `https://restcountries.com/v3.1` | Datos de países |
| Open-Meteo | `https://api.open-meteo.com/v1` | Clima sin API key |

Las tres APIs son públicas y no requieren autenticación.  
Todas las llamadas tienen un timeout de **10 segundos**.

---

## Estructura del proyecto

```
fastapi-vps-lab/
├── app/
│   ├── main.py              # App, lifespan, endpoints raíz
│   ├── config.py            # Variables de entorno
│   ├── routers/
│   │   └── external.py      # Endpoints /external/*
│   └── services/
│       ├── posts_service.py      # JSONPlaceholder
│       ├── countries_service.py  # REST Countries
│       └── weather_service.py    # Open-Meteo
├── .env.example
├── requirements.txt
└── README.md
```

---

## Troubleshooting

**`ModuleNotFoundError: No module named 'app'`**  
Ejecutar uvicorn desde la raíz del proyecto, no desde dentro de `app/`.

```bash
# Correcto
cd fastapi-vps-lab
uvicorn app.main:app --reload

# Incorrecto
cd fastapi-vps-lab/app
uvicorn main:app --reload
```

**502 Bad Gateway al llamar un endpoint externo**  
La API externa devolvió un error HTTP. Verificar que los servicios externos estén operativos:
- JSONPlaceholder: `https://jsonplaceholder.typicode.com/posts/1`
- REST Countries: `https://restcountries.com/v3.1/name/argentina`
- Open-Meteo: `https://api.open-meteo.com/v1/forecast?latitude=-25.29&longitude=-57.65&current_weather=true`

**504 Gateway Timeout**  
La API externa no respondió en 10 segundos. Puede ser un problema de red en el VPS o caída temporal del servicio externo.

**Puerto 8000 en uso**  
```bash
# Ver qué proceso usa el puerto
sudo lsof -i :8000

# Usar otro puerto
uvicorn app.main:app --port 8001
```

**El servicio systemd no arranca**  
```bash
sudo journalctl -u fastapi-vps-lab -n 50
```
Verificar que la ruta en `WorkingDirectory` y `ExecStart` sea correcta para tu usuario y servidor.

##Decisiones técnicas
**¿Por qué FastAPI?**
Porque permite crear endpoints de forma simple y rápida con Python.
 Una ventaja clave es que genera documentación automática en `/docs` sin configuración extra, lo que facilita probar y compartir la API. 
También soporta funciones asíncronas con `async/await` de forma nativa, lo que lo hace eficiente para manejar múltiples requests al mismo tiempo.

**¿Por qué HTTPX?**
Usé HTTPX para consumir las APIs externas porque soporta `async/await`, igual que FastAPI.
 Esto permite hacer llamadas a APIs externas sin bloquear el servidor mientras espera la respuesta

**¿Por qué separar la lógica en `services`?**
Para que cada archivo tenga una responsabilidad clara. `posts_service.py` sabe cómo hablar con JSONPlaceholder, `countries_service.py` con REST Countries, y `weather_service.py` con Open-Meteo.
Si cambia una API externa, solo modifico un archivo sin tocar el resto del proyecto.

**¿Diferencia entre Uvicorn manual y systemd?**
Con Uvicorn manual el servidor muere si cierro la terminal o el VPS se reinicia.
Con `systemd` el servidor es un servicio del sistema operativo: arranca automáticamente cuando el VPS enciende, se reinicia solo si falla, y sigue corriendo aunque cierre la sesión SSH. 
Para producción siempre se usa `systemd` o algo equivalente.
