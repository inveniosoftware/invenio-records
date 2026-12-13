# SPDX-FileCopyrightText: 2026 Graz University of Technology.
# SPDX-License-Identifier: MIT

"""Create version index."""

import sqlalchemy as sa
from alembic import op

revision = "b7e2a94c1d03"
down_revision = "66db9c49c699"
branch_labels = ()
depends_on = None


def upgrade():
    """Create the Continuum composite indexes."""
    op.create_index(
        "ix_records_metadata_version_pk_transaction_id",
        "records_metadata_version",
        ["id", sa.text("transaction_id DESC")],
        unique=False,
    )
    op.create_index(
        "ix_records_metadata_version_pk_validity",
        "records_metadata_version",
        ["id", "transaction_id", "end_transaction_id"],
        unique=False,
    )


def downgrade():
    """Drop the Continuum composite indexes."""
    op.drop_index(
        "ix_records_metadata_version_pk_validity",
        table_name="records_metadata_version",
    )
    op.drop_index(
        "ix_records_metadata_version_pk_transaction_id",
        table_name="records_metadata_version",
    )
