from sqlmodel import SQLModel
from app.db.session import engine

def initialize_database() -> None:
    SQLModel.metadata.create_all(engine)
