"""Create the login and account rate limit table."""

from alembic import op
import sqlalchemy as sa


revision = '20261210_auth_rate_limits'
down_revision = '20261022_account_release'
branch_labels = None
depends_on = None


def upgrade():
    bind = op.get_bind()
    if not sa.inspect(bind).has_table('auth_rate_limits'):
        op.create_table(
            'auth_rate_limits',
            sa.Column('id', sa.String(length=64), nullable=False),
            sa.Column('window_start', sa.DateTime(timezone=True), nullable=False),
            sa.Column('attempts', sa.Integer(), nullable=False),
            sa.PrimaryKeyConstraint('id'),
        )


def downgrade():
    op.drop_table('auth_rate_limits')
