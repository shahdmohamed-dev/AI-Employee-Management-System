"""add role to users

Revision ID: d4f8a2c6b9e3
Revises: c9a7e6d4f2b1
Create Date: 2026-09-19
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op


revision: str = "d4f8a2c6b9e3"
down_revision: Union[str, Sequence[str], None] = "c9a7e6d4f2b1"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Attach every login account to a role, defaulting existing accounts to User."""
    op.add_column("user", sa.Column("role_id", sa.Integer(), nullable=True))
    op.execute(
        """
        UPDATE `user`
        SET role_id = (SELECT role_id FROM `role` WHERE role_name = 'User' LIMIT 1)
        WHERE role_id IS NULL
        """
    )
    op.alter_column("user", "role_id", existing_type=sa.Integer(), nullable=False)
    op.create_foreign_key(
        "fk_user_role_id_role", "user", "role", ["role_id"], ["role_id"]
    )


def downgrade() -> None:
    op.drop_constraint("fk_user_role_id_role", "user", type_="foreignkey")
    op.drop_column("user", "role_id")
