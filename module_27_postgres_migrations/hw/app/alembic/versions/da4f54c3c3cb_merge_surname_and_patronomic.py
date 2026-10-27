"""merge surname and patronomic

Revision ID: da4f54c3c3cb
Revises: 0acd61bcedfb, 97f95b971722
Create Date: 2026-10-27 17:38:57.229458

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'da4f54c3c3cb'
down_revision: Union[str, Sequence[str], None] = ('0acd61bcedfb', '97f95b971722')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
