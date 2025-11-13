from decimal import ROUND_HALF_UP, Decimal
from typing import Iterable

from sqlalchemy.ext.asyncio import AsyncSession

from src.db.models import CalcResult


def compute_total_cost(materials: Iterable[dict]) -> Decimal:
    total = Decimal("0")
    for material in materials:
        qty = Decimal(str(material["qty"]))
        price = Decimal(str(material["price_rub"]))
        total += qty * price
    return total.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)


async def persist_calculation(session: AsyncSession, total_cost: Decimal) -> CalcResult:
    record = CalcResult(total_cost_rub=total_cost)
    session.add(record)
    await session.commit()
    await session.refresh(record)
    return record
