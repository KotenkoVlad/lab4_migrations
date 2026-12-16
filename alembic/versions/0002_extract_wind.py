"""move wind columns to weather_wind

Revision ID: 0002
Revises: 0001
"""
import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None

DIRECTIONS = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
              "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]


def wind_direction_type():
    # Тип вже створено міграцією 0001, тому create_type=False (для Postgres)
    return sa.Enum(*DIRECTIONS, name="wind_direction_enum", create_type=False)


def upgrade() -> None:
    # 1. нова таблиця
    op.create_table(
        "weather_wind",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("weather_id", sa.Integer, sa.ForeignKey("weather.id", ondelete="CASCADE"),
                  nullable=False, unique=True),
        sa.Column("wind_mph", sa.Float),
        sa.Column("wind_kph", sa.Float),
        sa.Column("wind_degree", sa.Integer),
        sa.Column("wind_direction", wind_direction_type()),
        sa.Column("gust_mph", sa.Float),
        sa.Column("gust_kph", sa.Float),
    )
    # 2. переносимо наявні дані, нічого не втрачаємо
    op.execute("""
        INSERT INTO weather_wind
            (weather_id, wind_mph, wind_kph, wind_degree, wind_direction, gust_mph, gust_kph)
        SELECT id, wind_mph, wind_kph, wind_degree, wind_direction, gust_mph, gust_kph
        FROM weather
    """)
    # 3. прибираємо колонки з weather
    for col in ["wind_mph", "wind_kph", "wind_degree", "wind_direction", "gust_mph", "gust_kph"]:
        op.drop_column("weather", col)


def downgrade() -> None:
    op.add_column("weather", sa.Column("wind_mph", sa.Float))
    op.add_column("weather", sa.Column("wind_kph", sa.Float))
    op.add_column("weather", sa.Column("wind_degree", sa.Integer))
    op.add_column("weather", sa.Column("wind_direction", wind_direction_type()))
    op.add_column("weather", sa.Column("gust_mph", sa.Float))
    op.add_column("weather", sa.Column("gust_kph", sa.Float))
    op.execute("""
        UPDATE weather SET
            wind_mph = (SELECT wind_mph FROM weather_wind WHERE weather_id = weather.id),
            wind_kph = (SELECT wind_kph FROM weather_wind WHERE weather_id = weather.id),
            wind_degree = (SELECT wind_degree FROM weather_wind WHERE weather_id = weather.id),
            wind_direction = (SELECT wind_direction FROM weather_wind WHERE weather_id = weather.id),
            gust_mph = (SELECT gust_mph FROM weather_wind WHERE weather_id = weather.id),
            gust_kph = (SELECT gust_kph FROM weather_wind WHERE weather_id = weather.id)
    """)
    op.drop_table("weather_wind")