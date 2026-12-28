"""seed default roles

Revision ID: c9a7e6d4f2b1
Revises: b3e043ae7f6e
Create Date: 2026-09-18
"""

from typing import Sequence, Union

from alembic import op


revision: str = "c9a7e6d4f2b1"
down_revision: Union[str, Sequence[str], None] = "b3e043ae7f6e"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add the built-in roles when they do not already exist."""
    for role_name in ("User", "Admin"):
        op.execute(
            f"""
            INSERT INTO `role` (role_name)
            SELECT '{role_name}'
            WHERE NOT EXISTS (
                SELECT 1 FROM `role` WHERE role_name = '{role_name}'
            )
            """
        )


def downgrade() -> None:
    """Keep seeded data: an earlier database may already have had these roles."""
    pass
