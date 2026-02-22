from fastapi import FastAPI
from app.routers import empleados, departamentos, sedes
from app.db.database import initialize_database
from app.core.application import get_application


app = get_application()


initialize_database()

app.include_router(empleados.router)
app.include_router(departamentos.router)
app.include_router(sedes.router)

