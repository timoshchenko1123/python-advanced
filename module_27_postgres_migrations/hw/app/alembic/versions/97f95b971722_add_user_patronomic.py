"""add user.patronomic

Revision ID: 97f95b971722
Revises: 0ee780b1fc54
Create Date: 2026-10-27 17:13:28.148313

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '97f95b971722'
down_revision: Union[str, Sequence[str], None] = '0ee780b1fc54'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("users", sa.Column("patronomic", sa.VARCHAR(50)))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("users", "patronomic")
