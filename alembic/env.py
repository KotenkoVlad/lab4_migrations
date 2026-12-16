from alembic import context
from sqlalchemy import create_engine, pool

from app.config import DATABASE_URL
from app.models import Base

config = context.config
target_metadata = Base.metadata


def get_url() -> str:
    # alembic -x url=... upgrade head  -> міграція іншої бази
    return context.get_x_argument(as_dictionary=True).get("url") or DATABASE_URL


def run_migrations_offline() -> None:
    context.configure(url=get_url(), target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    engine = create_engine(get_url(), poolclass=pool.NullPool)
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
