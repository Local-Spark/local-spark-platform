"""Accept carousel runs after multi-page storage is available."""

from alembic import op

revision = "0138_lab_carousel_format"
down_revision = "0137_lab_carousel_pages"
branch_labels = None
depends_on = None


def _formats(values):
    op.drop_constraint("creation_lab_runs_format_check", "creation_lab_runs", type_="check")
    op.create_check_constraint("creation_lab_runs_format_check", "creation_lab_runs", f"format IN ({values})")


def upgrade():
    _formats("'auto','photo','story','reel','story_video','carousel_motion'")


def downgrade():
    _formats("'auto','photo','story','reel','story_video'")
