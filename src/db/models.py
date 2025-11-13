import datetime

from sqlalchemy import DateTime, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from .session import Base


class CalcResult(Base):
    __tablename__ = "calc_results"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    total_cost_rub: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=datetime.datetime.now(datetime.timezone.utc),
    )
