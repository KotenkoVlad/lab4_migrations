from datetime import date

from sqlalchemy.orm import Session

from app.models import Weather
from app.repositories.weather_repository import WeatherRepository


class WeatherService:
    def __init__(self, session: Session):
        self.repo = WeatherRepository(session)

    def search(self, country: str, day: date, city: str | None = None,
               safe: bool | None = None) -> list[Weather]:
        return self.repo.find(country, day, city, safe)