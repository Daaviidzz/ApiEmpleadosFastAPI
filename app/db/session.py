from sqlmodel import create_engine, Session
from app.core.settings import app_settings


# Sin volumenes:
# "sqlite:///./database.db"

#con volumen:
db_url = app_settings.db_connection_string or "sqlite:///./database.db"


is_sqlite = db_url.startswith("sqlite")
connect_args = {"check_same_thread": False} if is_sqlite else {}

engine = create_engine(
    db_url,
    echo=app_settings.development_mode,
    connect_args=connect_args
)

def get_session():
    with Session(engine) as session:
        yield session