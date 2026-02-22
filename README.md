# 🚀 Guía de Puesta en Marcha: Sistema de Gestión de Empleados

Este documento detalla el procedimiento para configurar, poblar y desplegar la API utilizando una arquitectura de contenedores Docker y SQLite/PostgreSQL.

---

## 🏗️ 1. Estructura del Proyecto

Para que el despliegue sea exitoso, asegúrate de mantener esta jerarquía de archivos:

```text
.
├── app/                # Código fuente (Models, DB, Routers, Services)
├── .env                # Variables de entorno
├── Dockerfile          # Receta de la imagen (Alpine)
├── docker-compose.yml  # Orquestador de servicios
├── requirements.txt    # Librerías (FastAPI, SQLModel, Faker, etc.)
├── DatosPrueba.py      # Script para poblar la base de datos
└── database.db         # Archivo SQLite (se genera en la raíz
```

## 📦 2. Configuración de Archivos Base

### A. Dependencias (requirements.txt)

Lista de paquetes necesarios para el funcionamiento y generación de datos aleatorios:

fastapi
sqlmodel
uvicorn
pydantic-settings
psycopg2-binary
faker

---

### B. Receta de Imagen (Dockerfile)

Optimizado para Alpine Linux para reducir el peso.
Importante: Copia el archivo .db desde la raíz local a la raíz del contenedor.

FROM python:3.12-alpine

WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiado de base de datos prepoblada y archivos de configuración
COPY database.db .
COPY .env .
COPY ./app ./app

EXPOSE 8000

CMD uvicorn app.main:app --host 0.0.0.0 --port 8000

---

## 🛠️ 3. Flujo de Trabajo: Poblado y Despliegue

Para garantizar que la API no arranque vacía, sigue este orden estrictamente:

1) Generar datos localmente

Ejecuta el script de Faker desde tu terminal para crear la base de datos inicial en la raíz:

python DatosPrueba.py

2) Construir y Levantar

Al ejecutar el comando de Docker, el archivo database.db recién creado se empaquetará dentro de la imagen:

docker-compose up --build -d

---

## ⚙️ 4. Modos de Operación y Persistencia

Recurso: Configuración
- Modo PostgreSQL (Producción): DATABASE_URL activa en el archivo .env
- Modo SQLite (Desarrollo): Comentar DATABASE_URL en el .env

Recurso: Persistencia
- Modo PostgreSQL (Producción): Los datos viven en el volumen postgres_data
- Modo SQLite (Desarrollo): Los datos viven en el archivo database.db

Recurso: Preparación
- Modo PostgreSQL (Producción): Requiere el servicio db en docker-compose
- Modo SQLite (Desarrollo): Requiere ejecutar DatosPrueba.py primero

---

## 🔍 5. Verificación y Pruebas

Una vez el contenedor esté corriendo (checkeable con docker ps):

Documentación Swagger:
http://localhost:8080/docs

Comprobación de Datos:
Realiza un GET al endpoint de empleados para confirmar los 50 registros generados.

Logs en tiempo real:
Si algo falla, revisa la salida de la API con:

docker-compose logs -f api

---

❗ IMPORTANTE

Si realizas cambios en las clases de models/, recuerda:

1. Eliminar el archivo database.db viejo
2. Volver a ejecutar el seeder
3. Reconstruir el contenedor con el flag --build

docker-compose up --build -d
