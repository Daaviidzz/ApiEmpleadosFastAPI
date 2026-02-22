from fastapi import FastAPI

def get_application() -> FastAPI:

    application = FastAPI(
        title="API de Gestión de Empleados En Python",
        description="Sistema para administración de empleados",
        version="2.0.0"
    )
    return application
