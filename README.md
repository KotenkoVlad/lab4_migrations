# Лабораторна 4. Міграція бази даних

Котенко Владислав, група КМ-42

Погодна БД (Global Weather Repository) з міграціями на Alembic. Варіант 9: категорія «вітер».
Python, SQLAlchemy, Alembic, Postgres, MySQL.

## Архітектура
- `app/models`: ORM-моделі
- `app/repositories`: запити до БД
- `app/services`: імпорт CSV, правила («чи виходити на вулицю»), копіювання між БД
- `app/cli`: консольний інтерфейс

## Етапи (гілки)
| Гілка | Що зроблено |
|---|---|
| `stage-1-create-db` | Таблиця `weather` з усіма колонками вітру, імпорт CSV |
| `stage-2-refactor` | Міграція 0002: вітер винесено в `weather_wind`, дані перенесено без втрат |
| `stage-3-bool-column` | Міграція 0003: колонка `is_safe_to_go_out`, наявні рядки заповнено за формулою |
| `stage-4-cli-and-mysql` | Консольний пошук, ті самі міграції накочено на MySQL, дані скопійовано |

## Запуск
1. `pip install sqlalchemy alembic psycopg2-binary pymysql cryptography pandas python-dotenv`
2. У `.env` задати `DATABASE_URL` (і `TARGET_DATABASE_URL` для MySQL).
3. `alembic upgrade head`
4. `python -m app.cli.main import data/GlobalWeatherRepository.csv`
5. `python -m app.cli.main search --country Ukraine --date 2024-05-16`
6. MySQL: `alembic -x url=<mysql-url> upgrade head`, потім `python -m app.cli.main copy`

## Формула «чи виходити на вулицю»
Так, якщо вітер не більше 36 км/год (10 м/с) і пориви не більше 54 км/год.