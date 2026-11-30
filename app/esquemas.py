"""Esquemas de Pydantic para validación y serialización de la API."""

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class PreguntaEntrada(BaseModel):
    """Datos requeridos para crear o actualizar una pregunta."""

    enunciado: str = Field(min_length=1)
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str

    @field_validator("enunciado")
    @classmethod
    def enunciado_no_vacio(cls, valor: str) -> str:
        if not valor.strip():
            raise ValueError("El enunciado no puede estar vacío.")
        return valor

    @model_validator(mode="after")
    def validar_respuesta_en_opciones(self) -> "PreguntaEntrada":
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones.")
        return self


class PreguntaSalida(BaseModel):
    """Representación pública de una pregunta almacenada."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadEntrada(BaseModel):
    """Datos requeridos para crear o actualizar una actividad con sus preguntas."""

    titulo: str = Field(min_length=1)
    descripcion: str = ""
    orden: int = Field(ge=1)
    preguntas: list[PreguntaEntrada] = Field(min_length=5)

    @field_validator("titulo")
    @classmethod
    def titulo_no_vacio(cls, valor: str) -> str:
        if not valor.strip():
            raise ValueError("El título no puede estar vacío.")
        return valor


class ActividadSalida(BaseModel):
    """Representación pública de una actividad con su lista de preguntas."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descripcion: str
    orden: int
    preguntas: list[PreguntaSalida]
