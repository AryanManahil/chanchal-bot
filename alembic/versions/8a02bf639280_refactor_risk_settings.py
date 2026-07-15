"""Refactor risk settings

Revision ID: 8a02bf639280
Revises: 2a26f22e13ca
Create Date: 2026-07-14 12:33:25.143059

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers
revision: str = "8a02bf639280"
down_revision: Union[str, Sequence[str], None] = "2a26f22e13ca"
branch_labels = None
depends_on = None


def upgrade() -> None:

    # =====================================================
    # NEW RISK SETTINGS
    # =====================================================

    op.add_column(
        "risk",
        sa.Column(
            "risk_mode",
            sa.String(length=20),
            nullable=False,
            server_default="DYNAMIC",
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "min_lot",
            sa.Float(),
            nullable=False,
            server_default="0.01",
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "max_lot",
            sa.Float(),
            nullable=False,
            server_default="5.0",
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "risk_reward_ratio",
            sa.Float(),
            nullable=False,
            server_default="2.0",
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "max_drawdown_percent",
            sa.Float(),
            nullable=False,
            server_default="15.0",
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "cooldown_seconds",
            sa.Integer(),
            nullable=False,
            server_default="300",
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "trading_session",
            sa.String(length=20),
            nullable=False,
            server_default="ALL",
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "close_all_on_daily_loss",
            sa.Boolean(),
            nullable=False,
            server_default="true",
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "disable_bot_on_daily_loss",
            sa.Boolean(),
            nullable=False,
            server_default="true",
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "close_all_on_disconnect",
            sa.Boolean(),
            nullable=False,
            server_default="true",
        ),
    )


    # =====================================================
    # EXISTING COLUMN SAFETY
    # =====================================================

    op.alter_column(
        "risk",
        "enabled",
        existing_type=sa.BOOLEAN(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "risk_percent",
        existing_type=sa.DOUBLE_PRECISION(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "stop_loss_pips",
        existing_type=sa.DOUBLE_PRECISION(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "take_profit_pips",
        existing_type=sa.DOUBLE_PRECISION(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "trailing_stop",
        existing_type=sa.BOOLEAN(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "trailing_stop_pips",
        existing_type=sa.DOUBLE_PRECISION(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "break_even",
        existing_type=sa.BOOLEAN(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "break_even_pips",
        existing_type=sa.DOUBLE_PRECISION(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "max_daily_loss_percent",
        existing_type=sa.DOUBLE_PRECISION(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "max_daily_profit_percent",
        existing_type=sa.DOUBLE_PRECISION(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "max_trades_per_day",
        existing_type=sa.INTEGER(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "max_open_positions",
        existing_type=sa.INTEGER(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "allow_buy",
        existing_type=sa.BOOLEAN(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "allow_sell",
        existing_type=sa.BOOLEAN(),
        nullable=False,
    )


    op.alter_column(
        "risk",
        "allow_news_trading",
        existing_type=sa.BOOLEAN(),
        nullable=False,
    )


    # =====================================================
    # CHANGE RELATIONSHIP
    # BOT BASED --> USER BASED
    # =====================================================


    op.drop_index(
        "ix_risk_bot_id",
        table_name="risk",
    )


    op.drop_index(
        "ix_risk_user_id",
        table_name="risk",
    )


    op.create_index(
        "ix_risk_user_id",
        "risk",
        ["user_id"],
        unique=True,
    )


    op.drop_constraint(
        "risk_bot_id_fkey",
        "risk",
        type_="foreignkey",
    )


    op.drop_column(
        "risk",
        "bot_id",
    )


    op.drop_column(
        "risk",
        "use_fixed_lot",
    )



def downgrade() -> None:


    # =====================================================
    # RESTORE OLD STRUCTURE
    # =====================================================


    op.add_column(
        "risk",
        sa.Column(
            "bot_id",
            sa.INTEGER(),
            nullable=False,
        ),
    )


    op.add_column(
        "risk",
        sa.Column(
            "use_fixed_lot",
            sa.BOOLEAN(),
            nullable=True,
        ),
    )


    op.create_foreign_key(
        "risk_bot_id_fkey",
        "risk",
        "bots",
        ["bot_id"],
        ["id"],
    )


    op.drop_index(
        "ix_risk_user_id",
        table_name="risk",
    )


    op.create_index(
        "ix_risk_user_id",
        "risk",
        ["user_id"],
        unique=False,
    )


    op.drop_column(
        "risk",
        "close_all_on_disconnect",
    )


    op.drop_column(
        "risk",
        "disable_bot_on_daily_loss",
    )


    op.drop_column(
        "risk",
        "close_all_on_daily_loss",
    )


    op.drop_column(
        "risk",
        "trading_session",
    )


    op.drop_column(
        "risk",
        "cooldown_seconds",
    )


    op.drop_column(
        "risk",
        "max_drawdown_percent",
    )


    op.drop_column(
        "risk",
        "risk_reward_ratio",
    )


    op.drop_column(
        "risk",
        "max_lot",
    )


    op.drop_column(
        "risk",
        "min_lot",
    )


    op.drop_column(
        "risk",
        "risk_mode",
    )