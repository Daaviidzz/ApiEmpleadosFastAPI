from fastapi import APIRouter, Depends
from app.services.empleado_service import EmpleadoService
from app.schemas.empleado import EmpleadoCreate, EmpleadoUpdate, EmpleadoResponse

router = APIRouter(prefix="/empleados", tags=["Empleados"])

@router.post("/", response_model=EmpleadoResponse)
async def create_emples(emple: EmpleadoCreate, service: EmpleadoService = Depends()):
    return service.create(emple)

@router.get("/", response_model=list[EmpleadoResponse])
async def read_emples(service: EmpleadoService = Depends()):
    return service.get_all()

@router.get("/{id}", response_model=EmpleadoResponse)
async def read_emple(id: int, service: EmpleadoService = Depends()):
    return service.get_by_id(id)

@router.patch("/{id}", response_model=EmpleadoResponse)
async def update_emple(id: int, emple_data: EmpleadoUpdate, service: EmpleadoService = Depends()):
    return service.update(id, emple_data)

@router.delete("/{id}", response_model=dict)
async def delete_emple(id: int, service: EmpleadoService = Depends()):
    return service.delete(id)
