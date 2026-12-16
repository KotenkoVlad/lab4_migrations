from datetime import datetime, time

from sqlalchemy import DateTime, Enum, Float, String, Time
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.enums import WindDirection


class Weather(Base):
    __tablename__ = "weather"

    id: Mapped[int] = mapped_column(primary_key=True)
    location_name: Mapped[str] = mapped_column(String(100))
    country: Mapped[str] = mapped_column(String(100), index=True)
    last_updated: Mapped[datetime] = mapped_column(DateTime, index=True)
    sunrise: Mapped[time | None] = mapped_column(Time)

    wind_mph: Mapped[float | None] = mapped_column(Float)
    wind_kph: Mapped[float | None] = mapped_column(Float)
    wind_degree: Mapped[int | None]
    wind_direction: Mapped[WindDirection | None] = mapped_column(
        Enum(WindDirection, name="wind_direction_enum")
    )
    gust_mph: Mapped[float | None] = mapped_column(Float)
    gust_kph: Mapped[float | None] = mapped_column(Float)
