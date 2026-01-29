from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, text

from models.wine import WineReview


def to_pgvector_str(embedding: List[float]) -> str:
    # pgvector acepta texto con formato: [1,2,3]
    return "[" + ",".join(str(float(x)) for x in embedding) + "]"

#Para obtener el siguiente uid disponible
async def get_next_uid(session: AsyncSession) -> int:
    stmt = select(WineReview.uid).order_by(WineReview.uid.desc()).limit(1)
    result = await session.execute(stmt)
    last_uid = result.scalar_one_or_none()
    return (last_uid + 1) if last_uid is not None else 1


async def create_wine_review(
    session: AsyncSession,
    *,
    uid: int,
    country: Optional[str],
    description: Optional[str],
    designation: Optional[str],
    points: Optional[int],
    price: Optional[float],
    province: Optional[str],
    region: Optional[str],
    variety: Optional[str],
    embedding: List[float],
) -> WineReview:
    wine_db = WineReview(
        uid=uid,
        country=country,
        description=description,
        designation=designation,
        points=points,
        price=price,
        province=province,
        region=region,
        variety=variety,
        description_vector=embedding,
    )

    session.add(wine_db)
    await session.commit()
    await session.refresh(wine_db)
    return wine_db

#lsita de diccionarios con los resultados de la busqueda semantica
async def semantic_search(
    session: AsyncSession,
    *,
    query_embedding: List[float],
    k: int,
) -> List[Dict[str, Any]]:
    sql = text(
        """
        SELECT
            uid, country, description, designation, points, price, province, region, variety,
            (description_vector <=> (:q)::vector) AS distance
        FROM winereviews
        WHERE description_vector IS NOT NULL
        ORDER BY description_vector <=> (:q)::vector
        LIMIT :k
        """
    )
#convierte a string el embedding de la consulta
    q_vec = to_pgvector_str(query_embedding)
    result = await session.execute(sql, {"q": q_vec, "k": int(k)})
    rows = result.mappings().all()
    return [dict(r) for r in rows]
