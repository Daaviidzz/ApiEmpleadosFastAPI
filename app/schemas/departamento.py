from sqlmodel import SQLModel


class DepartamentoCreate(SQLModel):
    nombre:str
    ganancias:float |None=None
    sede_id:int

class DepartamentoResponse(DepartamentoCreate):
    id:int

class DepartamentoUpdate(SQLModel):
    nombre:str |None=None
    ganancias:float |None=None
