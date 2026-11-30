"""correcciones de las entrevistas: sacos, rendimiento del tostado, moneda e IGV

Revision ID: 0003_reposicion_y_acceso
Revises: 0002_correcciones_entrevistas
Create Date: 2026-11-30 18:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0003_reposicion_y_acceso"
down_revision: str | None = "0002_correcciones_entrevistas"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # J1 y J3 en lotes
    op.add_column("lotes", sa.Column("peso_saco_kg", sa.Numeric(precision=6, scale=2), nullable=True))
    op.add_column("lotes", sa.Column("moneda", sa.String(length=3), server_default="PEN", nullable=False))
    op.create_check_constraint("ck_lote_saco_positivo", "lotes", "peso_saco_kg IS NULL OR peso_saco_kg > 0")
    # J2
    op.add_column(
        "organizaciones",
        sa.Column("rendimiento_tostado", sa.Numeric(precision=4, scale=3), server_default="0.800", nullable=False),
    )
    op.create_table(
        "conversiones_tostado",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("tostador_id", sa.Integer(), nullable=False),
        sa.Column("kg_tostado", sa.Numeric(precision=10, scale=2), nullable=False),
        sa.Column("rendimiento", sa.Numeric(precision=4, scale=3), nullable=False),
        sa.Column("kg_verde", sa.Numeric(precision=10, scale=2), nullable=False),
        sa.Column("creado_en", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.ForeignKeyConstraint(["tostador_id"], ["organizaciones.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_conversiones_tostado_tostador_id"), "conversiones_tostado", ["tostador_id"], unique=False)
    # J3 en compras
    op.add_column("compras", sa.Column("moneda", sa.String(length=3), server_default="PEN", nullable=False))
    op.add_column("compras", sa.Column("tipo_cambio", sa.Numeric(precision=8, scale=4), server_default="1", nullable=False))
    op.add_column("compras", sa.Column("igv_aplica", sa.Boolean(), server_default="false", nullable=False))
    op.add_column("compras", sa.Column("igv_porcentaje", sa.Numeric(precision=5, scale=2), server_default="18", nullable=False))


def downgrade() -> None:
    for columna in ("igv_porcentaje", "igv_aplica", "tipo_cambio", "moneda"):
        op.drop_column("compras", columna)
    op.drop_index(op.f("ix_conversiones_tostado_tostador_id"), table_name="conversiones_tostado")
    op.drop_table("conversiones_tostado")
    op.drop_column("organizaciones", "rendimiento_tostado")
    op.drop_constraint("ck_lote_saco_positivo", "lotes", type_="check")
    op.drop_column("lotes", "moneda")
    op.drop_column("lotes", "peso_saco_kg")
