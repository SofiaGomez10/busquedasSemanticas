from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from db.database import get_db
from services import wine as wine_service
from schemas.wine import (
    WineIndexRequest,
    WineIndexResponse,
    WineSearchRequest,
    WineSearchResponse,
)

router = APIRouter()

@router.post(
    "/index",
    response_model=WineIndexResponse,
    status_code=status.HTTP_201_CREATED
)

async def index_wine(
    wine: WineIndexRequest,
    db: AsyncSession = Depends(get_db),
):
    obj = await wine_service.index_wine(db, wine)
    return obj


@router.post(
    "/search",
    response_model=WineSearchResponse,
    status_code=status.HTTP_200_OK
)
async def search_wine(
    wine: WineSearchRequest,
    db: AsyncSession = Depends(get_db),
):
    return await wine_service.search_wine(db, wine.query, wine.k)
