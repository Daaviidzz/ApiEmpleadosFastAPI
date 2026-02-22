from sqlmodel import Session, select
from fastapi import Depends, HTTPException
from app.models.departamento import Departamento
from app.schemas.departamento import DepartamentoCreate, DepartamentoResponse, DepartamentoUpdate
from app.db.session import get_session

class DepartamentoService:
    def __init__(self, session: Session = Depends(get_session)):
        self.session = session

    def create(self, departamento_data: DepartamentoCreate) -> DepartamentoResponse:
        departamento = Departamento(**departamento_data.model_dump())
        self.session.add(departamento)
        self.session.commit()
        self.session.refresh(departamento)
        return DepartamentoResponse(**departamento.model_dump())

    def get_all(self):
        return self.session.exec(select(Departamento)).all()

    def get_by_id(self, id: int):
        return self.session.get(Departamento, id)

    def update(self, id: int, depar_data: DepartamentoUpdate) -> Departamento:
        depar = self.session.get(Departamento, id)
        if not depar:
            raise HTTPException(status_code=404, detail="Departamento no encontrado")

        depar_dict = depar_data.model_dump(exclude_unset=True)
        for key, value in depar_dict.items():
            setattr(depar, key, value)

        self.session.add(depar)
        self.session.commit()
        self.session.refresh(depar)
        return depar

    def delete(self, id: int):
        depar = self.session.get(Departamento, id)
        if not depar:
            raise HTTPException(status_code=404, detail="Departamento no encontrado")
        self.session.delete(depar)
        self.session.commit()
        return {"message": "Departamento eliminado exitosamente"}