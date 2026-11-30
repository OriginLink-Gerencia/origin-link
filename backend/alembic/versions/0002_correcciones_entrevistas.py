"""correcciones de las entrevistas: ficha técnica del lote, recepción con calidad y documentos

Revision ID: 0002_correcciones_entrevistas
Revises: 0001_modelo_inicial
Create Date: 2026-11-30 14:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0002_correcciones_entrevistas"
down_revision: str | None = "0001_modelo_inicial"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # Lote: Á1 a Á5
    op.add_column("lotes", sa.Column("codigo_proveedor", sa.String(length=20), nullable=True))
    op.add_column("lotes", sa.Column("zona", sa.String(length=120), nullable=True))
    op.add_column("lotes", sa.Column("proceso_detalle", sa.String(length=160), nullable=True))
    op.add_column("lotes", sa.Column("humedad_pct", sa.Numeric(precision=5, scale=2), nullable=True))
    op.add_column("lotes", sa.Column("actividad_agua", sa.Numeric(precision=4, scale=3), nullable=True))
    op.add_column("lotes", sa.Column("densidad", sa.Numeric(precision=8, scale=2), nullable=True))
    op.add_column("lotes", sa.Column("densidad_unidad", sa.String(length=10), nullable=True))
    op.add_column("lotes", sa.Column("puntaje_cata", sa.Numeric(precision=5, scale=2), nullable=True))
    op.add_column(
        "lotes",
        sa.Column(
            "escala",
            sa.Enum("NANOLOTE", "LOTE_GRANDE", "LOTE_MASIVO", name="escalalote", native_enum=False, length=20),
            nullable=True,
        ),
    )
    op.create_index(op.f("ix_lotes_codigo_proveedor"), "lotes", ["codigo_proveedor"], unique=False)
    op.create_check_constraint("ck_lote_humedad", "lotes", "humedad_pct IS NULL OR (humedad_pct >= 0 AND humedad_pct <= 100)")
    op.create_check_constraint("ck_lote_aw", "lotes", "actividad_agua IS NULL OR (actividad_agua >= 0 AND actividad_agua <= 1)")
    op.create_check_constraint("ck_lote_puntaje", "lotes", "puntaje_cata IS NULL OR (puntaje_cata >= 0 AND puntaje_cata <= 100)")

    # Recepción: G1 y G2
    op.add_column("recepciones", sa.Column("precio_final_kg", sa.Numeric(precision=10, scale=2), nullable=True))
    op.add_column("recepciones", sa.Column("motivo_variacion_precio", sa.String(length=200), nullable=True))
    op.add_column("recepciones", sa.Column("puntaje_cata", sa.Numeric(precision=5, scale=2), nullable=True))
    op.add_column("recepciones", sa.Column("notas_sabor", sa.Text(), nullable=True))
    op.add_column("recepciones", sa.Column("notas_aroma", sa.Text(), nullable=True))
    op.add_column("recepciones", sa.Column("humedad_pct", sa.Numeric(precision=5, scale=2), nullable=True))
    op.add_column("recepciones", sa.Column("actividad_agua", sa.Numeric(precision=4, scale=3), nullable=True))
    op.add_column("recepciones", sa.Column("resultados_laboratorio", sa.Text(), nullable=True))

    # Documentos del lote: HU-12 y G3
    op.create_table(
        "documentos_lote",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("lote_id", sa.Integer(), nullable=False),
        sa.Column("organizacion_id", sa.Integer(), nullable=False),
        sa.Column(
            "tipo",
            sa.Enum(
                "FICHA_TECNICA", "ANALISIS_CALIDAD", "GUIA_TRANSPORTE", "CERTIFICACION", "TRAZABILIDAD", "OTRO",
                name="tipodocumento", native_enum=False, length=20,
            ),
            nullable=False,
        ),
        sa.Column("nombre_archivo", sa.String(length=200), nullable=False),
        sa.Column("tipo_contenido", sa.String(length=100), nullable=False),
        sa.Column("tamano_bytes", sa.Integer(), nullable=False),
        sa.Column("contenido", sa.LargeBinary(), nullable=False),
        sa.Column("creado_en", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.CheckConstraint("tamano_bytes > 0", name="ck_documento_tamano"),
        sa.ForeignKeyConstraint(["lote_id"], ["lotes.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["organizacion_id"], ["organizaciones.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_documentos_lote_lote_id"), "documentos_lote", ["lote_id"], unique=False)
    op.create_index(op.f("ix_documentos_lote_organizacion_id"), "documentos_lote", ["organizacion_id"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_documentos_lote_organizacion_id"), table_name="documentos_lote")
    op.drop_index(op.f("ix_documentos_lote_lote_id"), table_name="documentos_lote")
    op.drop_table("documentos_lote")
    for columna in (
        "resultados_laboratorio", "actividad_agua", "humedad_pct", "notas_aroma", "notas_sabor",
        "puntaje_cata", "motivo_variacion_precio", "precio_final_kg",
    ):
        op.drop_column("recepciones", columna)
    op.drop_constraint("ck_lote_puntaje", "lotes", type_="check")
    op.drop_constraint("ck_lote_aw", "lotes", type_="check")
    op.drop_constraint("ck_lote_humedad", "lotes", type_="check")
    op.drop_index(op.f("ix_lotes_codigo_proveedor"), table_name="lotes")
    for columna in (
        "escala", "puntaje_cata", "densidad_unidad", "densidad", "actividad_agua", "humedad_pct",
        "proceso_detalle", "zona", "codigo_proveedor",
    ):
        op.drop_column("lotes", columna)
