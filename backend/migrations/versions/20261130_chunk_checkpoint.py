from alembic import op
import sqlalchemy as sa
revision = "20261130checkpoint"
down_revision = "20261110tokens"
branch_labels = None
depends_on = None

def upgrade():
    op.add_column("text_chunks", sa.Column("analysis_checkpoint", sa.JSON(), nullable=True))

def downgrade():
    op.drop_column("text_chunks", "analysis_checkpoint")
