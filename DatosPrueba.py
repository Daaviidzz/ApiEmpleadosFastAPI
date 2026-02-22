from sqlmodel import SQLModel, Session, delete
from faker import Faker
import random

from app.db.session import engine
from app.models.departamento import Departamento
from app.models.empleado import Empleado
from app.models.sede import Sede

fake = Faker("es_ES")

def seed_database():
    try:
        SQLModel.metadata.create_all(engine)

        with Session(engine) as session:
            session.exec(delete(Empleado))
            session.exec(delete(Departamento))
            session.exec(delete(Sede))
            session.commit()

            sedes = []
            for _ in range(3):
                sede = Sede(nombre=fake.city())
                session.add(sede)
                sedes.append(sede)

            session.commit()
            for s in sedes:
                session.refresh(s)

            departamentos = []
            for _ in range(6):
                departamento = Departamento(
                    nombre=fake.company(),
                    ganancias=round(random.uniform(100000, 1000000), 2),
                    sede_id=random.choice(sedes).id
                )
                session.add(departamento)
                departamentos.append(departamento)

            session.commit()
            for d in departamentos:
                session.refresh(d)

            for _ in range(50):
                empleado = Empleado(
                    nombre=fake.first_name(),
                    apellido=fake.last_name(),
                    genero=random.choice(["Masculino", "Femenino"]),
                    edad=random.randint(21, 65),
                    imagen_uri="https://thispersondoesnotexist.com/",
                    departamento_id=random.choice(departamentos).id
                )
                session.add(empleado)

            session.commit()
            print("✅ OK")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    seed_database()