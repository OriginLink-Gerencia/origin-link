"""EP-03 Gestión colaborativa de lotes."""

from __future__ import annotations

from decimal import Decimal

from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, Integer, LargeBinary, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base_mixins import Timestamps
from app.models.enums import EscalaLote, ProcesoCafe, TipoDocumento
from app.models.identidad import Organizacion
from app.models.proveedores import Proveedor


class Lote(Timestamps, Base):
    """Lote de café verde.

    - Publicado por una cooperativa (HU-08): `organizacion_proveedora_id` = la cooperativa. Lo ven todos
      los tostadores vinculados con ella.
    - Registrado por el tostador para un proveedor sin cuenta (HU-11): `proveedor_id` = ficha del
      directorio del tostador. Solo lo ve ese tostador.
    """

    __tablename__ = "lotes"
    __table_args__ = (
        # Exactamente un origen: publicado por una cooperativa (HU-08) O registrado por el tostador (HU-11)
        CheckConstraint(
            "(organizacion_proveedora_id IS NOT NULL AND proveedor_id IS NULL) OR "
            "(organizacion_proveedora_id IS NULL AND proveedor_id IS NOT NULL)",
            name="ck_lote_un_solo_origen",
        ),
        CheckConstraint("cantidad_disponible_kg >= 0", name="ck_lote_cantidad_no_negativa"),
        CheckConstraint("altitud_msnm IS NULL OR altitud_msnm >= 0", name="ck_lote_altitud_no_negativa"),
        CheckConstraint("peso_saco_kg IS NULL OR peso_saco_kg > 0", name="ck_lote_saco_positivo"),
        CheckConstraint("humedad_pct IS NULL OR (humedad_pct >= 0 AND humedad_pct <= 100)", name="ck_lote_humedad"),
        CheckConstraint("actividad_agua IS NULL OR (actividad_agua >= 0 AND actividad_agua <= 1)", name="ck_lote_aw"),
        CheckConstraint("puntaje_cata IS NULL OR (puntaje_cata >= 0 AND puntaje_cata <= 100)", name="ck_lote_puntaje"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    organizacion_proveedora_id: Mapped[int | None] = mapped_column(
        ForeignKey("organizaciones.id", ondelete="CASCADE"), index=True
    )
    proveedor_id: Mapped[int | None] = mapped_column(ForeignKey("proveedores.id", ondelete="CASCADE"), index=True)

    codigo: Mapped[str] = mapped_column(String(40))  # código interno del proveedor, ej. "JAEN-2026-07"
    region: Mapped[str] = mapped_column(String(100))  # procedencia: departamento / provincia
    finca: Mapped[str | None] = mapped_column(String(120))
    variedad: Mapped[str] = mapped_column(String(80))
    proceso: Mapped[ProcesoCafe] = mapped_column(Enum(ProcesoCafe, native_enum=False, length=20))
    cosecha: Mapped[str] = mapped_column(String(20))  # ej. "2026" o "2026-A"
    altitud_msnm: Mapped[int | None] = mapped_column(Integer)
    caracteristicas: Mapped[str | None] = mapped_column(Text)  # notas sensoriales, puntaje declarado, etc.

    # Disponibilidad y condiciones de abastecimiento (HU-10)
    cantidad_disponible_kg: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    precio_kg: Mapped[Decimal] = mapped_column(Numeric(10, 2))  # soles por kg
    cantidad_minima_kg: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=0, server_default="0")
    plazo_entrega_dias: Mapped[int] = mapped_column(Integer, default=7, server_default="7")
    publicado: Mapped[bool] = mapped_column(default=True, server_default="true")

    # J1: presentación del lote (kg por saco, ej. 46 o 69) y moneda del precio (J3)
    peso_saco_kg: Mapped[Decimal | None] = mapped_column(Numeric(6, 2))
    moneda: Mapped[str] = mapped_column(String(3), default="PEN", server_default="PEN")

    # Á1: código corto del proveedor con prefijo de país (ej. "PE-MC"), junto al nombre y buscable
    codigo_proveedor: Mapped[str | None] = mapped_column(String(20), index=True)
    # Á2: zona o localidad, separada del nombre de la finca/parcela
    zona: Mapped[str | None] = mapped_column(String(120))
    # Á3: detalle cuando el proceso es combinado u "Otro" (ej. "Lavado con fermentación anaeróbica de 72 h")
    proceso_detalle: Mapped[str | None] = mapped_column(String(160))
    # Á4: mediciones de calidad declaradas por el proveedor
    humedad_pct: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    actividad_agua: Mapped[Decimal | None] = mapped_column(Numeric(4, 3))
    densidad: Mapped[Decimal | None] = mapped_column(Numeric(8, 2))
    densidad_unidad: Mapped[str | None] = mapped_column(String(10))  # "g/L" o "kg/m3"
    puntaje_cata: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    # Á5: escala del lote, indicada a mano
    escala: Mapped[EscalaLote | None] = mapped_column(Enum(EscalaLote, native_enum=False, length=20))

    organizacion_proveedora: Mapped[Organizacion | None] = relationship()
    proveedor: Mapped[Proveedor | None] = relationship()


class DocumentoLote(Base):
    """HU-12 / G3: archivos de un lote. El proveedor adjunta fichas y análisis; el tostador, sus guías y respaldos.

    Se guardan en la base de datos (Cloud Run no tiene disco persistente). Los sube una organización y los
    ve quien puede ver el lote; los del tostador son privados de ese tostador.
    """

    __tablename__ = "documentos_lote"
    __table_args__ = (CheckConstraint("tamano_bytes > 0", name="ck_documento_tamano"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    lote_id: Mapped[int] = mapped_column(ForeignKey("lotes.id", ondelete="CASCADE"), index=True)
    organizacion_id: Mapped[int] = mapped_column(ForeignKey("organizaciones.id", ondelete="CASCADE"), index=True)
    tipo: Mapped[TipoDocumento] = mapped_column(Enum(TipoDocumento, native_enum=False, length=20))
    nombre_archivo: Mapped[str] = mapped_column(String(200))
    tipo_contenido: Mapped[str] = mapped_column(String(100))
    tamano_bytes: Mapped[int] = mapped_column(Integer)
    contenido: Mapped[bytes] = mapped_column(LargeBinary)
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    lote: Mapped[Lote] = relationship()
    organizacion: Mapped[Organizacion] = relationship()
