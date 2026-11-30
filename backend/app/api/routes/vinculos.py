"""HU-07 Ver mis vínculos (vista de la cooperativa). La vista del tostador es GET /proveedores."""

from datetime import UTC

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import exigir_cooperativa
from app.db.session import get_db
from app.models.enums import EstadoVinculo
from app.models.identidad import Usuario
from app.models.proveedores import Proveedor
from app.schemas.proveedores import VinculoOut

router = APIRouter(prefix="/vinculos", tags=["vinculos"])


def _vinculo_out(prov: Proveedor) -> VinculoOut:
    usos = [i.usada_en for i in prov.invitaciones if i.usada_en is not None]
    desde = max(usos) if usos else prov.actualizado_en  # sin invitación (vínculo directo): última actualización
    contacto = prov.tostador.usuarios[0] if prov.tostador.usuarios else None
    return VinculoOut(
        proveedor_id=prov.id,
        tostador_id=prov.tostador_id,
        tostador=prov.tostador.nombre,
        tostador_ruc=prov.tostador.ruc,
        tostador_region=prov.tostador.region,
        tostador_contacto=contacto.nombre if contacto else None,
        tostador_email=contacto.email if contacto else None,
        estado=prov.estado_vinculo,
        vinculado_desde=desde if desde.tzinfo else desde.replace(tzinfo=UTC),
    )


@router.get("", response_model=list[VinculoOut])
def listar(usuario: Usuario = Depends(exigir_cooperativa), db: Session = Depends(get_db)) -> list[VinculoOut]:
    """Tostadores con los que la cooperativa comparte lotes (VINCULADOS) y los que esperan su aprobación (A1)."""
    consulta = (
        select(Proveedor)
        .where(
            Proveedor.organizacion_proveedora_id == usuario.organizacion_id,
            Proveedor.estado_vinculo.in_([EstadoVinculo.VINCULADO, EstadoVinculo.PENDIENTE]),
        )
        .order_by(Proveedor.id)
    )
    return [_vinculo_out(prov) for prov in db.scalars(consulta)]


def _pendiente(db: Session, usuario: Usuario, proveedor_id: int) -> Proveedor:
    prov = db.scalar(
        select(Proveedor).where(
            Proveedor.id == proveedor_id, Proveedor.organizacion_proveedora_id == usuario.organizacion_id
        )
    )
    if prov is None:
        raise HTTPException(status_code=404, detail="Solicitud no encontrada")
    if prov.estado_vinculo != EstadoVinculo.PENDIENTE:
        raise HTTPException(status_code=409, detail="La solicitud ya fue resuelta")
    return prov


@router.post("/{proveedor_id}/aprobar", response_model=VinculoOut)
def aprobar(
    proveedor_id: int, usuario: Usuario = Depends(exigir_cooperativa), db: Session = Depends(get_db)
) -> VinculoOut:
    """A1: el proveedor verifica al comprador y habilita sus compras y la vista de sus lotes."""
    prov = _pendiente(db, usuario, proveedor_id)
    prov.estado_vinculo = EstadoVinculo.VINCULADO
    db.commit()
    db.refresh(prov)
    return _vinculo_out(prov)


@router.post("/{proveedor_id}/rechazar", status_code=status.HTTP_204_NO_CONTENT)
def rechazar(
    proveedor_id: int, usuario: Usuario = Depends(exigir_cooperativa), db: Session = Depends(get_db)
) -> Response:
    """A1: el comprador no queda habilitado; el tostador puede volver a invitar."""
    prov = _pendiente(db, usuario, proveedor_id)
    prov.estado_vinculo = EstadoVinculo.SIN_VINCULAR
    prov.organizacion_proveedora_id = None
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
