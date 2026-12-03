"""Admit vertical Story video runs in the local creation workflow."""

from alembic import op

revision = "0136_lab_video_formats"
down_revision = "0135_lab_board_revision"
branch_labels = None
depends_on = None


def replace_formats(values):
    op.drop_constraint("creation_lab_runs_format_check", "creation_lab_runs", type_="check")
    op.create_check_constraint("creation_lab_runs_format_check", "creation_lab_runs", f"format IN ({values})")


def upgrade():
    replace_formats("'auto','photo','story','reel','story_video'")


def downgrade():
    replace_formats("'auto','photo','story','reel'")
