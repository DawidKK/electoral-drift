"""make election identity unique

Revision ID: 0003_unique_election_identity
Revises: 0002_add_canonical_regions
Create Date: 2026-11-27
"""

from collections.abc import Sequence

from alembic import op

revision: str = "0003_unique_election_identity"
down_revision: str | None = "0002_add_canonical_regions"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # Description is a label, not identity. Fails if duplicates already exist; merge them first.
    op.create_unique_constraint(
        "uq_elections_date_type_round",
        "elections",
        ["election_date", "election_type", "round"],
        schema="core",
    )


def downgrade() -> None:
    op.drop_constraint("uq_elections_date_type_round", "elections", schema="core", type_="unique")
