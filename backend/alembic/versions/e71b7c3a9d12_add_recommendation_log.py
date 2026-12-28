"""add recommendation log

Revision ID: e71b7c3a9d12
Revises: d4f8a2c6b9e3
"""

from alembic import op
import sqlalchemy as sa


revision = "e71b7c3a9d12"
down_revision = "d4f8a2c6b9e3"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "recommendation_log",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("requested_at", sa.DateTime(), nullable=False),
        sa.Column("request_data", sa.JSON(), nullable=False),
        sa.Column("results", sa.JSON(), nullable=False),
    )


def downgrade():
    op.drop_table("recommendation_log")
