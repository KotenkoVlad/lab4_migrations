from datetime import datetime, time

from sqlalchemy import DateTime, String, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Weather(Base):
    __tablename__ = "weather"

    id: Mapped[int] = mapped_column(primary_key=True)
    location_name: Mapped[str] = mapped_column(String(100))
    country: Mapped[str] = mapped_column(String(100), index=True)
    last_updated: Mapped[datetime] = mapped_column(DateTime, index=True)
    sunrise: Mapped[time | None] = mapped_column(Time)

    wind: Mapped["WeatherWind | None"] = relationship(
        back_populates="weather", uselist=False, cascade="all, delete-orphan"
    )