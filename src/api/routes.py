from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.session import get_session
from src.schemas.calc import CalcRequest, CalcResponse
from src.services.calculation import compute_total_cost, persist_calculation

router = APIRouter()


@router.post("/calc", response_model=CalcResponse)
async def calculate_cost(
    payload: CalcRequest,
    session: AsyncSession = Depends(get_session),
) -> CalcResponse:
    """Validate request, calculate total cost, persist and respond."""
    materials_data = [material.dict() for material in payload.materials]
    total_cost = compute_total_cost(materials_data)
    await persist_calculation(session, total_cost)
    return CalcResponse(total_cost_rub=total_cost)
