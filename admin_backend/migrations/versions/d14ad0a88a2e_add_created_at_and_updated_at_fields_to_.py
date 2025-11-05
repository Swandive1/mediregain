"""Add created_at and updated_at fields to products table

Revision ID: d14ad0a88a2e
Revises: f7a025d4138a
Create Date: 2025-09-28 14:57:08.333382

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'd14ad0a88a2e'
down_revision = 'f7a025d4138a'
branch_labels = None
depends_on = None


def upgrade():
    # Add created_at and updated_at columns to products table
    op.add_column('products', sa.Column('created_at', sa.DateTime(), nullable=True))
    op.add_column('products', sa.Column('updated_at', sa.DateTime(), nullable=True))
    
    # Set created_at to current timestamp for existing records
    # We'll use a safe approach since scraped_at is a string field
    op.execute("UPDATE products SET created_at = datetime('now') WHERE created_at IS NULL")
    op.execute("UPDATE products SET updated_at = datetime('now') WHERE updated_at IS NULL")


def downgrade():
    # Remove the added columns
    op.drop_column('products', 'updated_at')
    op.drop_column('products', 'created_at')
