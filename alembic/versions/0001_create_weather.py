"""create weather table

Revision ID: 0001
Revises:
"""
import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

DIRECTIONS = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
              "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]


def upgrade() -> None:
    op.create_table(
        "weather",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("location_name", sa.String(100), nullable=False),
        sa.Column("country", sa.String(100), nullable=False),
        sa.Column("last_updated", sa.DateTime, nullable=False),
        sa.Column("sunrise", sa.Time),
        sa.Column("wind_mph", sa.Float),
        sa.Column("wind_kph", sa.Float),
        sa.Column("wind_degree", sa.Integer),
        sa.Column("wind_direction", sa.Enum(*DIRECTIONS, name="wind_direction_enum")),
        sa.Column("gust_mph", sa.Float),
        sa.Column("gust_kph", sa.Float),
    )
    op.create_index("ix_weather_country", "weather", ["country"])
    op.create_index("ix_weather_last_updated", "weather", ["last_updated"])


def downgrade() -> None:
    op.drop_index("ix_weather_last_updated", table_name="weather")
    op.drop_index("ix_weather_country", table_name="weather")
    op.drop_table("weather")
    if op.get_bind().dialect.name == "postgresql":
        op.execute("DROP TYPE IF EXISTS wind_direction_enum")
