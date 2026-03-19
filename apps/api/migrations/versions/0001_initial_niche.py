"""initial niche table

Revision ID: 0001_initial_niche
Revises:
Create Date: 2026-03-19
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "0001_initial_niche"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    niche_status = sa.Enum("active", "inactive", name="niche_status")
    niche_status.create(op.get_bind(), checkfirst=True)

    op.create_table(
        "niches",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("name", sa.String(length=120), nullable=False, unique=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("status", niche_status, nullable=False, server_default="inactive"),
        sa.Column("score_total", sa.Float(), nullable=False),
        sa.Column("score_monetization", sa.Float(), nullable=False),
        sa.Column("score_content_frequency", sa.Float(), nullable=False),
        sa.Column("score_competition", sa.Float(), nullable=False),
        sa.Column("score_fit", sa.Float(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("niches")
    sa.Enum("active", "inactive", name="niche_status").drop(op.get_bind(), checkfirst=True)
