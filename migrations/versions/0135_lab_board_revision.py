"""Permit the Lab to replace the evidence pointer on an undecided checkpoint."""

from alembic import op

revision = "0135_lab_board_revision"
down_revision = "0134_lab_reel_budget_lift"
branch_labels = None
depends_on = None


def upgrade():
    op.execute("GRANT UPDATE(trace_id,content_sha256) ON creation_lab_checkpoints TO meu_braco_direito_app")


def downgrade():
    op.execute("REVOKE UPDATE(trace_id,content_sha256) ON creation_lab_checkpoints FROM meu_braco_direito_app")
