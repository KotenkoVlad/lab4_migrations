from sqlalchemy import Engine, func, select, text

from app.models import Base


def copy_database(source: Engine, target: Engine, chunk_size: int = 5000) -> dict[str, tuple[int, int]]:
    """Копіює всі таблиці з source в target (схема вже створена через alembic)."""
    result = {}
    with source.connect() as src, target.begin() as dst:
        for table in Base.metadata.sorted_tables:  # спочатку батьківські таблиці
            rows = src.execute(select(table).order_by(table.c.id)).mappings()
            while chunk := rows.fetchmany(chunk_size):
                dst.execute(table.insert(), [dict(r) for r in chunk])
            if dst.dialect.name == "postgresql":  # вирівнюємо лічильник id
                dst.execute(text(
                    f"SELECT setval(pg_get_serial_sequence('{table.name}', 'id'), "
                    f"COALESCE(MAX(id), 1)) FROM {table.name}"
                ))
            n_src = src.scalar(select(func.count()).select_from(table))
            n_dst = dst.scalar(select(func.count()).select_from(table))
            result[table.name] = (n_src, n_dst)
    return result