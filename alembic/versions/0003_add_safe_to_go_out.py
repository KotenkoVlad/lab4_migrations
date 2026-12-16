"""add is_safe_to_go_out to weather_wind

Revision ID: 0003
Revises: 0002
"""
import sqlalchemy as sa
from alembic import op

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # server_default потрібен, щоб існуючі рядки пройшли NOT NULL
    op.add_column(
        "weather_wind",
        sa.Column("is_safe_to_go_out", sa.Boolean, nullable=False, server_default=sa.false()),
    )
    # Заповнюємо наявні рядки тією ж формулою, що й app/services/rules.py
    op.execute("""
        UPDATE weather_wind
        SET is_safe_to_go_out = CASE
            WHEN wind_kph IS NOT NULL AND wind_kph <= 36
                 AND (gust_kph IS NULL OR gust_kph <= 54)
            THEN TRUE ELSE FALSE END
    """)


def downgrade() -> None:
    op.drop_column("weather_wind", "is_safe_to_go_out")