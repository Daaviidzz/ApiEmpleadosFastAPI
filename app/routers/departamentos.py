from fastapi import APIRouter, Depends
from app.services.departamento_service import DepartamentoService
from app.schemas.departamento import DepartamentoCreate, DepartamentoResponse, DepartamentoUpdate

router = APIRouter(prefix="/departamentos", tags=["Departamentos"])

@router.post("/", response_model=DepartamentoResponse)
async def create_departs(depar: DepartamentoCreate, service: DepartamentoService = Depends()):
    return service.create(depar)

@router.get("/", response_model=list[DepartamentoResponse])
async def read_departs(service: DepartamentoService = Depends()):
    return service.get_all()

@router.get("/{id}", response_model=DepartamentoResponse)
async def read_depart(id: int, service: DepartamentoService = Depends()):
    return service.get_by_id(id)

@router.patch("/{id}", response_model=DepartamentoResponse)
async def update_depart(id: int, depar_data: DepartamentoUpdate, service: DepartamentoService = Depends()):
    return service.update(id, depar_data)

@router.delete("/{id}", response_model=dict)
async def delete_depart(id: int, service: DepartamentoService = Depends()):
    return service.delete(id)
