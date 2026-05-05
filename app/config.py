import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME: str = os.getenv("APP_NAME", "FastAPI VPS Lab")
DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"

JSONPLACEHOLDER_BASE_URL: str = os.getenv("JSONPLACEHOLDER_BASE_URL", "https://jsonplaceholder.typicode.com")
REST_COUNTRIES_BASE_URL: str = os.getenv("REST_COUNTRIES_BASE_URL", "https://restcountries.com/v3.1")
OPEN_METEO_BASE_URL: str = os.getenv("OPEN_METEO_BASE_URL", "https://api.open-meteo.com/v1")
