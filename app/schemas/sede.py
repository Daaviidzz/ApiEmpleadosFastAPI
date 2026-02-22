from sqlmodel import SQLModel


class SedeCreate(SQLModel):
    nombre:str

class SedeResponse(SedeCreate):
    id:int

class SedeUpdate(SQLModel):
    nombre:str|None=None