import enum
from datetime import datetime
from typing import Optional

from sqlalchemy import BigInteger, ForeignKey, DateTime, func, String
from sqlalchemy import Enum as SqlEnum
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(AsyncAttrs,DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"  # noqa

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id: Mapped[int] = mapped_column(BigInteger)
    username: Mapped[Optional[str]]


class Bet(Base):
    __tablename__ = 'bets'  # noqa

    id: Mapped[int] = mapped_column(primary_key=True)
    lot_id: Mapped[int] = mapped_column(ForeignKey('lots.id'))
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))

    amount: Mapped[int] = mapped_column()
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())


class LotStatus(enum.Enum):
    ACTIVE = "active"
    CLOSED = "closed"
    CANCELLED = "cancelled"


class Lot(Base):
    __tablename__ = 'lots' # noqa

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    description: Mapped[str] = mapped_column(String(200))
    photo: Mapped[str]
    start_price: Mapped[int]
    step_bet: Mapped[int]
    end_date: Mapped[datetime]
    status: Mapped[LotStatus] = mapped_column(SqlEnum(LotStatus), default=LotStatus.ACTIVE)


