"""refactor risk management

Revision ID: 2a26f22e13ca
Revises: e8fe1a257546
Create Date: 2026-07-14 11:33:21.812557

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2a26f22e13ca'
down_revision: Union[str, Sequence[str], None] = 'e8fe1a257546'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
