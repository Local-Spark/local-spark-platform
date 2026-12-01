"""Allow lab reel runs to lift budget_usd_micros for Maestro admit."""

from alembic import op

revision = "0134_lab_reel_budget_lift"
down_revision = "0133_motion_music"
branch_labels = None
depends_on = None


def upgrade():
    # Flow v2 MessageCreation lifts UI $2–$3 drafts to 4× AI reservation before plan_motion.
    op.execute("GRANT UPDATE(budget_usd_micros) ON creation_lab_runs TO meu_braco_direito_app")


def downgrade():
    op.execute("REVOKE UPDATE(budget_usd_micros) ON creation_lab_runs FROM meu_braco_direito_app")
