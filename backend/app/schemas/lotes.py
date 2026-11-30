"""EP-03 Gestión colaborativa de lotes (HU-08 a HU-11)."""

from datetime import datetime
from decimal import Decimal

import re
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

from app.models.enums import EscalaLote, ProcesoCafe, TipoDocumento
from app.schemas.comunes import Esquema, Kg, Medida, Soles


# Catálogos para los formularios (Á3). La variedad es texto libre: la lista solo sugiere.
VARIEDADES_PERU = [
    "Typica", "Bourbon", "Caturra", "Catuaí", "Pache", "Catimor", "Gesha", "Pacamara",
    "Maragogipe", "Mundo Novo", "Castillo", "Colombia", "Java", "SL-28", "Marsellesa",
]  # fmt: skip
UNIDADES_DENSIDAD = ("g/L", "kg/m3")
_CODIGO_PROVEEDOR = re.compile(r"^[A-Z]{2}-[A-Z0-9]{2,8}$")


class LoteIn(BaseModel):
    """HU-08 (cooperativa) y HU-11 (tostador, indicando `proveedor_id` de su directorio)."""

    proveedor_id: int | None = None  # solo HU-11
    codigo: str = Field(min_length=1, max_length=40)
    region: str = Field(min_length=2, max_length=100)
    finca: str | None = Field(default=None, max_length=120)
    variedad: str = Field(min_length=2, max_length=80)
    proceso: ProcesoCafe
    cosecha: str = Field(min_length=4, max_length=20)
    altitud_msnm: int | None = Field(default=None, ge=0, le=5000)
    caracteristicas: str | None = None
    cantidad_disponible_kg: Kg
    precio_kg: Soles
    cantidad_minima_kg: Kg = Decimal(0)
    plazo_entrega_dias: int = Field(default=7, ge=0, le=180)
    codigo_proveedor: str | None = Field(default=None, max_length=20)  # Á1, ej. "PE-MC"
    zona: str | None = Field(default=None, max_length=120)  # Á2
    proceso_detalle: str | None = Field(default=None, max_length=160)  # Á3
    humedad_pct: Decimal | None = Field(default=None, ge=0, le=100, max_digits=5, decimal_places=2)  # Á4
    actividad_agua: Decimal | None = Field(default=None, ge=0, le=1, max_digits=4, decimal_places=3)
    densidad: Decimal | None = Field(default=None, gt=0, max_digits=8, decimal_places=2)
    densidad_unidad: str | None = None
    puntaje_cata: Decimal | None = Field(default=None, ge=0, le=100, max_digits=5, decimal_places=2)
    escala: EscalaLote | None = None  # Á5
    peso_saco_kg: Decimal | None = Field(default=None, gt=0, le=200, max_digits=6, decimal_places=2)  # J1
    moneda: Literal["PEN", "USD"] = "PEN"  # J3: moneda del precio

    @field_validator("codigo_proveedor")
    @classmethod
    def formato_codigo(cls, valor: str | None) -> str | None:
        if valor is None or not valor.strip():
            return None
        valor = valor.strip().upper()
        if not _CODIGO_PROVEEDOR.match(valor):
            raise ValueError("El código del proveedor lleva país y siglas, por ejemplo PE-MC")
        return valor

    @model_validator(mode="after")
    def reglas_ficha(self):
        if self.proceso == ProcesoCafe.OTRO and not (self.proceso_detalle or "").strip():
            raise ValueError("Describe el proceso cuando eliges «Otro»")
        if self.densidad is not None and self.densidad_unidad not in UNIDADES_DENSIDAD:
            raise ValueError("Indica la unidad de la densidad: g/L o kg/m3")
        if self.densidad is None:
            self.densidad_unidad = None
        return self


class DisponibilidadUpdate(BaseModel):
    """HU-10: solo se envían los campos que cambian."""

    cantidad_disponible_kg: Kg | None = None
    precio_kg: Soles | None = None
    cantidad_minima_kg: Kg | None = None
    plazo_entrega_dias: int | None = Field(default=None, ge=0, le=180)
    publicado: bool | None = None
    peso_saco_kg: Decimal | None = Field(default=None, gt=0, le=200, max_digits=6, decimal_places=2)


class LoteOut(Esquema):
    id: int
    proveedor_id: int | None = None  # ficha del directorio del tostador a la que pertenece (None para la cooperativa)
    proveedor_nombre: str  # nombre de la cooperativa o del proveedor del directorio
    registrado_por_tostador: bool  # True en HU-11
    codigo: str
    codigo_proveedor: str | None = None
    # Á2: orden de la ficha de origen
    region: str
    zona: str | None = None
    finca: str | None
    altitud_msnm: int | None
    variedad: str
    proceso: ProcesoCafe
    proceso_detalle: str | None = None
    cosecha: str
    caracteristicas: str | None
    # Á4 y Á5
    humedad_pct: Medida | None = None
    actividad_agua: Medida | None = None
    densidad: Medida | None = None
    densidad_unidad: str | None = None
    puntaje_cata: Medida | None = None
    escala: EscalaLote | None = None
    peso_saco_kg: Medida | None = None  # J1: presentación en kg por saco
    moneda: str = "PEN"  # J3
    cantidad_disponible_kg: Kg
    precio_kg: Soles
    cantidad_minima_kg: Kg
    plazo_entrega_dias: int
    agotado: bool  # cantidad_disponible_kg == 0
    actualizado_en: datetime


class DocumentoOut(Esquema):
    id: int
    lote_id: int
    tipo: TipoDocumento
    nombre_archivo: str
    tipo_contenido: str
    tamano_bytes: int
    subido_por: str  # nombre de la organización que lo adjuntó
    propio: bool  # lo adjuntó mi organización (puedo eliminarlo)
    creado_en: datetime


class CatalogosLoteOut(BaseModel):
    variedades: list[str]
    procesos: list[ProcesoCafe]
    escalas: list[EscalaLote]
    tipos_documento: list[TipoDocumento]
    unidades_densidad: list[str]
