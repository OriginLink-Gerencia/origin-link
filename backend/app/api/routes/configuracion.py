"""J2: rendimiento del tostado. Distingue los kg de café tostado que pide un cliente de los kg de café verde que
hay que comprar: verde = tostado ÷ rendimiento (el rendimiento es una fracción, 0.80 = 80 %)."""

from decimal import ROUND_CEILING, Decimal

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import exigir_tostador
from app.db.session import get_db
from app.models.identidad import ConversionTostado, Usuario
from app.schemas.comunes import Esquema, Kg, Medida

router = APIRouter(tags=["configuracion"])

Rendimiento = Field(ge=Decimal("0.5"), le=1, max_digits=4, decimal_places=3)


class ConfiguracionOut(BaseModel):
    rendimiento_tostado: Medida
    semanas_cobertura: int


class ConfiguracionIn(BaseModel):
    rendimiento_tostado: Decimal = Rendimiento


class ConversionIn(BaseModel):
    kg_tostado: Kg = Field(gt=0)
    rendimiento: Decimal | None = Field(default=None, ge=Decimal("0.5"), le=1, max_digits=4, decimal_places=3)


class ConversionOut(Esquema):
    id: int
    kg_tostado: Kg
    rendimiento: Medida  # el que se usó; queda guardado
    kg_verde: Kg
    creado_en: str


@router.get("/configuracion", response_model=ConfiguracionOut)
def ver(usuario: Usuario = Depends(exigir_tostador)) -> ConfiguracionOut:
    org = usuario.organizacion
    return ConfiguracionOut(rendimiento_tostado=org.rendimiento_tostado, semanas_cobertura=org.semanas_cobertura)


@router.put("/configuracion", response_model=ConfiguracionOut)
def actualizar(
    datos: ConfiguracionIn, usuario: Usuario = Depends(exigir_tostador), db: Session = Depends(get_db)
) -> ConfiguracionOut:
    org = usuario.organizacion
    org.rendimiento_tostado = datos.rendimiento_tostado
    db.commit()
    return ConfiguracionOut(rendimiento_tostado=org.rendimiento_tostado, semanas_cobertura=org.semanas_cobertura)


def _salida(c: ConversionTostado) -> ConversionOut:
    return ConversionOut(
        id=c.id,
        kg_tostado=c.kg_tostado,
        rendimiento=c.rendimiento,
        kg_verde=c.kg_verde,
        creado_en=c.creado_en.isoformat(),
    )


@router.post("/conversiones-tostado", response_model=ConversionOut, status_code=status.HTTP_201_CREATED)
def convertir(
    datos: ConversionIn, usuario: Usuario = Depends(exigir_tostador), db: Session = Depends(get_db)
) -> ConversionOut:
    """Pedido tostado → café verde necesario. Sin `rendimiento` usa el configurado; se guarda el que se usó."""
    rendimiento = datos.rendimiento or usuario.organizacion.rendimiento_tostado
    verde = (datos.kg_tostado / rendimiento).quantize(Decimal("0.01"), rounding=ROUND_CEILING)
    conversion = ConversionTostado(
        tostador_id=usuario.organizacion_id, kg_tostado=datos.kg_tostado, rendimiento=rendimiento, kg_verde=verde
    )
    db.add(conversion)
    db.commit()
    db.refresh(conversion)
    return _salida(conversion)


@router.get("/conversiones-tostado", response_model=list[ConversionOut])
def historial(usuario: Usuario = Depends(exigir_tostador), db: Session = Depends(get_db)) -> list[ConversionOut]:
    consulta = (
        select(ConversionTostado)
        .where(ConversionTostado.tostador_id == usuario.organizacion_id)
        .order_by(ConversionTostado.id.desc())
        .limit(20)
    )
    return [_salida(c) for c in db.scalars(consulta)]
