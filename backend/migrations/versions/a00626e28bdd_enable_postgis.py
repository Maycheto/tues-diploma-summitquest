"""enable postgis

Revision ID: a00626e28bdd
Revises:
Create Date: 2027-01-02 10:48:12.345293
"""

from alembic import op

revision = "a00626e28bdd"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS postgis")


def downgrade() -> None:
    # PostGIS stays enabled. Removing it could delete spatial data.
    pass
