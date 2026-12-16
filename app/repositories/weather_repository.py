from datetime import date

from sqlalchemy import Date, cast, func, select
from sqlalchemy.orm import Session, selectinload

from app.models import Weather, WeatherWind


class WeatherRepository:
    def __init__(self, session: Session):
        self.session = session

    def find(
        self,
        country: str,
        day: date,
        city: str | None = None,
        safe: bool | None = None,
    ) -> list[Weather]:
        stmt = (
            select(Weather)
            .options(selectinload(Weather.wind))
            .where(func.lower(Weather.country) == country.lower())
            .where(cast(Weather.last_updated, Date) == day)
            .order_by(Weather.location_name, Weather.last_updated)
        )
        if city:
            stmt = stmt.where(func.lower(Weather.location_name) == city.lower())
        if safe is not None:
            stmt = stmt.join(Weather.wind).where(WeatherWind.is_safe_to_go_out == safe)
        return list(self.session.scalars(stmt))