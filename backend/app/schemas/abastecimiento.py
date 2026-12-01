"""EP-04 Compras y recepciones (HU-13 a HU-15) · EP-05 Inventario (HU-16 a HU-18)."""

import datetime as dt
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field, model_validator

from app.models.enums import EstadoCompra, TipoMovimiento
from app.schemas.comunes import Esquema, Kg, KgConSigno, Medida, Soles


class CompraIn(BaseModel):
    lote_id: int
    cantidad_kg: Kg = Field(gt=0)
    precio_kg: Soles
    fecha_compra: dt.date
    fecha_entrega_acordada: dt.date
    observaciones: str | None = None
    # J3: sin moneda se usa la del lote; en USD el tipo de cambio (soles por dólar) es obligatorio
    moneda: Literal["PEN", "USD"] | None = None
    tipo_cambio: Decimal | None = Field(default=None, gt=0, max_digits=8, decimal_places=4)
    igv_aplica: bool = False  # el equipo validará las reglas por tipo de operación; aquí se elige por compra
    igv_porcentaje: Decimal = Field(default=Decimal(18), ge=0, le=30, max_digits=5, decimal_places=2)

    @model_validator(mode="after")
    def entrega_posterior(self):
        if self.fecha_entrega_acordada < self.fecha_compra:
            raise ValueError("La fecha de entrega no puede ser anterior a la fecha de compra")
        return self


class RecepcionIn(BaseModel):
    fecha_recepcion: dt.date
    cantidad_recibida_kg: Kg = Field(gt=0)  # una recepción sin nada recibido no genera entrada de inventario
    observaciones: str | None = None
    # G1: precio final (si no se indica, es el acordado) y motivo cuando cambia
    precio_final_kg: Soles | None = None
    motivo_variacion_precio: str | None = Field(default=None, max_length=200)
    # G2: evaluación de calidad al recibir
    puntaje_cata: Decimal | None = Field(default=None, ge=0, le=100, max_digits=5, decimal_places=2)
    notas_sabor: str | None = None
    notas_aroma: str | None = None
    humedad_pct: Decimal | None = Field(default=None, ge=0, le=100, max_digits=5, decimal_places=2)
    actividad_agua: Decimal | None = Field(default=None, ge=0, le=1, max_digits=4, decimal_places=3)
    resultados_laboratorio: str | None = None


class RecepcionOut(Esquema):
    id: int
    fecha_recepcion: dt.date
    cantidad_recibida_kg: Kg
    diferencia_kg: KgConSigno  # recibida - acordada (negativo = faltante)
    observaciones: str | None
    precio_acordado_kg: Soles
    precio_final_kg: Soles
    variacion_precio_kg: KgConSigno  # final - acordado (negativo = más barato)
    motivo_variacion_precio: str | None
    total_final: Soles  # recibido × precio final
    puntaje_cata: Medida | None = None
    notas_sabor: str | None = None
    notas_aroma: str | None = None
    humedad_pct: Medida | None = None
    actividad_agua: Medida | None = None
    resultados_laboratorio: str | None = None


class CompraOut(Esquema):
    id: int
    lote_id: int
    lote_codigo: str
    proveedor_id: int
    proveedor_nombre: str
    cantidad_kg: Kg
    precio_kg: Soles
    total: Soles  # subtotal sin IGV, en la moneda de la operación
    moneda: str
    tipo_cambio: Medida
    igv_aplica: bool
    igv_porcentaje: Medida
    igv_monto: Soles
    total_con_igv: Soles
    total_pen: Soles  # total con IGV convertido a soles
    fecha_compra: dt.date
    fecha_entrega_acordada: dt.date
    estado: EstadoCompra
    observaciones: str | None
    recepcion: RecepcionOut | None
    advertencia: str | None = None  # HU-13: "La cantidad supera lo disponible en el lote"


class PedidoRecibidoOut(Esquema):
    """Vista de la cooperativa de una compra hecha sobre uno de sus lotes."""

    id: int
    tostador: str
    lote_id: int
    lote_codigo: str
    cantidad_kg: Kg
    recibido_kg: Kg
    fecha_compra: dt.date
    fecha_entrega_acordada: dt.date
    estado: EstadoCompra


class MovimientoIn(BaseModel):
    """HU-16. ENTRADA no se registra a mano: la genera la recepción (HU-14)."""

    lote_id: int
    tipo: TipoMovimiento
    cantidad_kg: KgConSigno  # positiva; con signo solo en AJUSTE
    fecha: dt.date
    motivo: str | None = Field(default=None, max_length=200)

    @model_validator(mode="after")
    def reglas(self):
        if self.tipo == TipoMovimiento.ENTRADA:
            raise ValueError("Las entradas se generan al registrar una recepción")
        if self.tipo == TipoMovimiento.AJUSTE:
            if not self.motivo:
                raise ValueError("El ajuste requiere un motivo")
            if self.cantidad_kg == 0:
                raise ValueError("El ajuste no puede ser 0")
        elif self.cantidad_kg <= 0:
            raise ValueError("La cantidad debe ser mayor que 0")
        return self


class MovimientoOut(Esquema):
    id: int
    lote_id: int
    tipo: TipoMovimiento
    cantidad_kg: KgConSigno
    fecha: dt.date
    motivo: str | None
    compra_id: int | None = None  # compra de origen (solo en las ENTRADA)
    creado_en: dt.datetime


class ExistenciaLoteOut(BaseModel):
    lote_id: int
    lote_codigo: str
    proveedor_nombre: str
    existencias_kg: Kg


class ExistenciasOut(BaseModel):
    """HU-17."""

    total_kg: Kg
    lotes: list[ExistenciaLoteOut]


class ErrorFila(BaseModel):
    fila: int
    error: str


class ImportacionOut(BaseModel):
    """HU-18: si `errores` no está vacío, no se importó ninguna fila."""

    semanas_importadas: int
    desde: dt.date | None
    hasta: dt.date | None
    errores: list[ErrorFila]
