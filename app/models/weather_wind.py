from sqlalchemy import Boolean, Enum, Float, ForeignKey, false
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.enums import WindDirection


class WeatherWind(Base):
    __tablename__ = "weather_wind"

    id: Mapped[int] = mapped_column(primary_key=True)
    weather_id: Mapped[int] = mapped_column(
        ForeignKey("weather.id", ondelete="CASCADE"), unique=True
    )
    wind_mph: Mapped[float | None] = mapped_column(Float)
    wind_kph: Mapped[float | None] = mapped_column(Float)
    wind_degree: Mapped[int | None]
    wind_direction: Mapped[WindDirection | None] = mapped_column(
        Enum(WindDirection, name="wind_direction_enum")
    )
    gust_mph: Mapped[float | None] = mapped_column(Float)
    gust_kph: Mapped[float | None] = mapped_column(Float)

    is_safe_to_go_out: Mapped[bool] = mapped_column(
        Boolean, default=False, server_default=false()
    )
    weather: Mapped["Weather"] = relationship(back_populates="wind")