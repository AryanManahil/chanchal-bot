from logging.config import fileConfig
import os

from dotenv import load_dotenv

from sqlalchemy import engine_from_config, pool
from alembic import context

# Load .env FIRST (critical fix)
load_dotenv()

from app.db.database import Base

# Import ALL models (important for autogenerate)
from app.models.user import User
from app.models.trade import Trade
from app.models.signal import Signal
from app.models.audit_log import AuditLog
from app.models.bot import Bot
from app.models.risk import Risk

config = context.config

# -----------------------------
# DATABASE URL HANDLING
# -----------------------------
database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise ValueError("DATABASE_URL is not set in environment")

config.set_main_option("sqlalchemy.url", database_url)

# -----------------------------
# LOGGING
# -----------------------------
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# -----------------------------
# METADATA
# -----------------------------
target_metadata = Base.metadata


def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()