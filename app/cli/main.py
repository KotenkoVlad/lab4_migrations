import argparse
from datetime import date

from sqlalchemy import create_engine

from app.config import TARGET_DATABASE_URL
from app.database import SessionLocal, engine
from app.services.copy_service import copy_database
from app.services.import_service import import_csv
from app.services.weather_service import WeatherService


def cmd_import(args) -> None:
    with SessionLocal() as session:
        print(f"Імпортовано рядків: {import_csv(session, args.path)}")


def cmd_search(args) -> None:
    safe = {"yes": True, "no": False}.get(args.safe)
    with SessionLocal() as session:
        items = WeatherService(session).search(args.country, args.date, args.city, safe)
    if not items:
        print("Нічого не знайдено.")
        return
    for w in items:
        wd = w.wind
        print(f"{w.location_name}, {w.country} | {w.last_updated} | схід сонця: {w.sunrise}")
        if wd:
            print(f"  вітер: {wd.wind_kph} км/год ({wd.wind_mph} миль/год), "
                  f"{wd.wind_degree}° {wd.wind_direction.value if wd.wind_direction else '-'}, "
                  f"пориви: {wd.gust_kph} км/год")
            print(f"  виходити на вулицю: {'так' if wd.is_safe_to_go_out else 'ні'}")
    print(f"Усього записів: {len(items)}")


def cmd_copy(args) -> None:
    if not TARGET_DATABASE_URL:
        raise SystemExit("Задайте TARGET_DATABASE_URL у .env")
    target = create_engine(TARGET_DATABASE_URL)
    for table, (n_src, n_dst) in copy_database(engine, target).items():
        print(f"{table}: було {n_src}, стало {n_dst}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Погодна БД")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("import", help="завантажити CSV у БД")
    p.add_argument("path")
    p.set_defaults(func=cmd_import)

    p = sub.add_parser("search", help="знайти погоду за країною і датою")
    p.add_argument("--country", required=True)
    p.add_argument("--date", required=True, type=date.fromisoformat, help="YYYY-MM-DD")
    p.add_argument("--city")
    p.add_argument("--safe", choices=["yes", "no"], help="фільтр за 'чи варто виходити'")
    p.set_defaults(func=cmd_search)

    p = sub.add_parser("copy", help="скопіювати дані в TARGET_DATABASE_URL")
    p.set_defaults(func=cmd_copy)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()