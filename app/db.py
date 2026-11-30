"""Configuración del motor y sesiones de la base de datos."""

import os
from collections.abc import Generator

from sqlmodel import Session, SQLModel, create_engine

URL_BASE_DATOS = os.getenv("DATABASE_URL", "sqlite:///./plataforma.db")
argumentos = {"check_same_thread": False} if URL_BASE_DATOS.startswith("sqlite") else {}

motor = create_engine(URL_BASE_DATOS, connect_args=argumentos)


def crear_tablas() -> None:
    """Importa los modelos y crea las tablas que aún no existan."""
    import app.modelos  # noqa: F401

    SQLModel.metadata.create_all(motor)


def obtener_sesion() -> Generator[Session, None, None]:
    """Entrega una sesión de base de datos por cada petición."""
    with Session(motor) as sesion:
        yield sesion
