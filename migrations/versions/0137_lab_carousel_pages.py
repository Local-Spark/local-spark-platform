"""Ordered immutable page files for a private Lab version."""

from alembic import op

revision = "0137_lab_carousel_pages"
down_revision = "0136_lab_video_formats"
branch_labels = None
depends_on = None


def upgrade():
    op.execute("""CREATE TABLE creation_lab_version_pages (
      version_id uuid NOT NULL REFERENCES creation_lab_versions(id),
      position smallint NOT NULL CHECK(position BETWEEN 1 AND 5),
      render_operation_id uuid NOT NULL REFERENCES creation_lab_effects(id),
      object_key text NOT NULL,sha256 char(64) NOT NULL,
      size_bytes bigint NOT NULL CHECK(size_bytes BETWEEN 1 AND 52428800),
      duration_ms integer NOT NULL CHECK(duration_ms BETWEEN 5000 AND 8000),
      PRIMARY KEY(version_id,position),UNIQUE(version_id,render_operation_id))""")
    op.execute("ALTER TABLE creation_lab_version_pages ENABLE ROW LEVEL SECURITY")
    op.execute("ALTER TABLE creation_lab_version_pages FORCE ROW LEVEL SECURITY")
    scope = """EXISTS(SELECT 1 FROM creation_lab_versions v JOIN creation_lab_effects e ON e.run_id=v.run_id
           WHERE v.id=version_id AND e.id=render_operation_id AND e.kind='render' AND e.state='received')"""
    op.execute(f"""CREATE POLICY lab_private ON creation_lab_version_pages TO meu_braco_direito_app
           USING(EXISTS(SELECT 1 FROM creation_lab_versions v WHERE v.id=version_id)) WITH CHECK({scope})""")
    op.execute("GRANT SELECT,INSERT ON creation_lab_version_pages TO meu_braco_direito_app")


def downgrade():
    op.execute("DROP TABLE creation_lab_version_pages")
