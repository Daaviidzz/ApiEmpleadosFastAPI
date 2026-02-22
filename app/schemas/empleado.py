from sqlmodel import SQLModel


class EmpleadoCreate(SQLModel):
    nombre: str
    apellido:str
    departamento_id:int
    genero:str | None=None
    edad:int | None=None
    imagen_uri:str | None=None

class EmpleadoResponse(EmpleadoCreate):
    id :int

class EmpleadoUpdate(SQLModel):
    nombre: str | None=None
    apellido:str | None=None
    departamento_id:int | None=None
    genero:str | None=None
    edad:int | None=None
    imagen_uri:str | None=None