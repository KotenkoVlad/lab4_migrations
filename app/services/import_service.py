import pandas as pd
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Weather, WeatherWind
from app.models.enums import WindDirection
from app.services.rules import is_safe_to_go_out

WIND_FIELDS = ["wind_mph", "wind_kph", "wind_degree", "wind_direction", "gust_mph", "gust_kph"]

# З CSV беремо лише ці колонки (решту ORM не описує)
CSV_COLUMNS = [
    "location_name", "country", "last_updated", "sunrise",
    "wind_mph", "wind_kph", "wind_degree", "wind_direction",
    "gust_mph", "gust_kph",
]


def read_csv(path: str) -> list[dict]:
    df = pd.read_csv(path, usecols=CSV_COLUMNS)
    df["last_updated"] = pd.to_datetime(df["last_updated"])
    # "05:23 AM" -> time; "No sunrise" -> NaT -> None
    df["sunrise"] = pd.to_datetime(df["sunrise"], format="%I:%M %p", errors="coerce").dt.time
    df["wind_degree"] = df["wind_degree"].astype("Int64")
    df["wind_direction"] = df["wind_direction"].map(
        lambda v: WindDirection[v] if v in WindDirection.__members__ else None
    )
    df = df.astype(object).where(df.notna(), None)
    return df.to_dict("records")


def import_csv(session: Session, path: str, chunk_size: int = 5000) -> int:
    if session.scalar(select(func.count()).select_from(Weather)):
        print("Таблиця вже містить дані, імпорт пропущено.")
        return 0
    rows = read_csv(path)
    for i in range(0, len(rows), chunk_size):
        session.add_all(build_weather(r) for r in rows[i:i + chunk_size])
        session.flush()
    session.commit()
    return len(rows)


def build_weather(row: dict) -> Weather:
    wind = {k: row[k] for k in WIND_FIELDS}
    base = {k: v for k, v in row.items() if k not in WIND_FIELDS}
    wind["is_safe_to_go_out"] = is_safe_to_go_out(wind["wind_kph"], wind["gust_kph"])
    return Weather(**base, wind=WeatherWind(**wind))