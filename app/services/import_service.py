import pandas as pd
from sqlalchemy import func, insert, select
from sqlalchemy.orm import Session

from app.models import Weather
from app.models.enums import WindDirection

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
        session.execute(insert(Weather), rows[i:i + chunk_size])
    session.commit()
    return len(rows)
