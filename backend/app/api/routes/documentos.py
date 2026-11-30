"""HU-12 y G3: documentos de un lote (fichas, análisis, guías de transporte, certificaciones)."""

from pathlib import PurePath
from urllib.parse import quote

from fastapi import APIRouter, Depends, File, Form, HTTPException, Response, UploadFile, status
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.api.deps import get_usuario_actual
from app.db.session import get_db
from app.models.enums import TipoDocumento, TipoOrganizacion
from app.models.identidad import Usuario
from app.models.lotes import DocumentoLote, Lote
from app.schemas.lotes import DocumentoOut
from app.services.lotes import lotes_visibles

router = APIRouter(tags=["documentos"])

MAX_BYTES = 5 * 1024 * 1024
MAX_POR_ORGANIZACION = 10  # G3: al menos seis por lote; cada organización puede adjuntar hasta diez
EXTENSIONES = {".pdf", ".png", ".jpg", ".jpeg", ".docx", ".xlsx", ".csv"}


def _documento_a_out(doc: DocumentoLote, usuario: Usuario) -> DocumentoOut:
    return DocumentoOut(
        id=doc.id,
        lote_id=doc.lote_id,
        tipo=doc.tipo,
        nombre_archivo=doc.nombre_archivo,
        tipo_contenido=doc.tipo_contenido,
        tamano_bytes=doc.tamano_bytes,
        subido_por=doc.organizacion.nombre,
        propio=doc.organizacion_id == usuario.organizacion_id,
        creado_en=doc.creado_en,
    )


def _lote_visible(db: Session, usuario: Usuario, lote_id: int) -> Lote:
    lote = db.scalar(lotes_visibles(usuario).where(Lote.id == lote_id))
    if lote is None:
        raise HTTPException(status_code=404, detail="Lote no encontrado")  # no revela si existe (HU-04)
    return lote


def _visibles(usuario: Usuario):
    """Los documentos de un proveedor los ven los tostadores vinculados; los de un tostador, solo ese tostador."""
    return or_(
        DocumentoLote.organizacion_id == usuario.organizacion_id,
        DocumentoLote.organizacion.has(tipo=TipoOrganizacion.PROVEEDOR),
    )


@router.post("/lotes/{lote_id}/documentos", response_model=DocumentoOut, status_code=status.HTTP_201_CREATED)
async def adjuntar(
    lote_id: int,
    tipo: TipoDocumento = Form(...),
    archivo: UploadFile = File(...),
    usuario: Usuario = Depends(get_usuario_actual),
    db: Session = Depends(get_db),
) -> DocumentoOut:
    lote = _lote_visible(db, usuario, lote_id)
    nombre = PurePath(archivo.filename or "").name
    if PurePath(nombre).suffix.lower() not in EXTENSIONES:
        raise HTTPException(status_code=422, detail="Formato no permitido: usa PDF, imagen, Word, Excel o CSV")
    contenido = await archivo.read(MAX_BYTES + 1)
    if not contenido:
        raise HTTPException(status_code=422, detail="El archivo está vacío")
    if len(contenido) > MAX_BYTES:
        raise HTTPException(status_code=413, detail="El archivo supera los 5 MB")
    adjuntos = db.scalar(
        select(func.count(DocumentoLote.id)).where(
            DocumentoLote.lote_id == lote.id, DocumentoLote.organizacion_id == usuario.organizacion_id
        )
    )
    if adjuntos >= MAX_POR_ORGANIZACION:
        raise HTTPException(
            status_code=409, detail=f"Cada lote admite hasta {MAX_POR_ORGANIZACION} documentos por organización"
        )
    doc = DocumentoLote(
        lote_id=lote.id,
        organizacion_id=usuario.organizacion_id,
        tipo=tipo,
        nombre_archivo=nombre[:200],
        tipo_contenido=(archivo.content_type or "application/octet-stream")[:100],
        tamano_bytes=len(contenido),
        contenido=contenido,
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return _documento_a_out(doc, usuario)


@router.get("/lotes/{lote_id}/documentos", response_model=list[DocumentoOut])
def listar(
    lote_id: int, usuario: Usuario = Depends(get_usuario_actual), db: Session = Depends(get_db)
) -> list[DocumentoOut]:
    _lote_visible(db, usuario, lote_id)
    docs = db.scalars(
        select(DocumentoLote).where(DocumentoLote.lote_id == lote_id, _visibles(usuario)).order_by(DocumentoLote.id)
    )
    return [_documento_a_out(d, usuario) for d in docs]


def _documento_accesible(db: Session, usuario: Usuario, documento_id: int) -> DocumentoLote:
    doc = db.scalar(select(DocumentoLote).where(DocumentoLote.id == documento_id, _visibles(usuario)))
    if doc is None:
        raise HTTPException(status_code=404, detail="Documento no encontrado")
    _lote_visible(db, usuario, doc.lote_id)
    return doc


@router.get("/documentos/{documento_id}/descarga")
def descargar(
    documento_id: int, usuario: Usuario = Depends(get_usuario_actual), db: Session = Depends(get_db)
) -> Response:
    doc = _documento_accesible(db, usuario, documento_id)
    return Response(
        content=doc.contenido,
        media_type=doc.tipo_contenido,
        headers={"Content-Disposition": f"attachment; filename*=UTF-8''{quote(doc.nombre_archivo)}"},
    )


@router.delete("/documentos/{documento_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(
    documento_id: int, usuario: Usuario = Depends(get_usuario_actual), db: Session = Depends(get_db)
) -> Response:
    doc = _documento_accesible(db, usuario, documento_id)
    if doc.organizacion_id != usuario.organizacion_id:
        raise HTTPException(status_code=403, detail="Solo quien adjuntó el documento puede eliminarlo")
    db.delete(doc)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
