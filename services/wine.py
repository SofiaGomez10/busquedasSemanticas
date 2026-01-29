from typing import List, Dict, Any
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from sentence_transformers import SentenceTransformer

from core.config import settings
from crud import wine as wine_crud
from schemas.wine import (
    WineIndexRequest,
    WineIndexResponse,
    WineSearchResponse,
    WineSearchItem,
)

# Modelo de embeddings 
_model: SentenceTransformer | None = None

#carga perezosa del modelo
def _get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        _model = SentenceTransformer(settings.EMBEDDING_MODEL_NAME)
    return _model

# genera el embedding para un texto
def _embed_text(text_value: str) -> List[float]:
    model = _get_model()
    vec = model.encode(text_value, normalize_embeddings=True)
    vec_list = vec.tolist()

    if len(vec_list) != settings.EMBEDDING_DIM:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Embedding dim inválida. Esperado {settings.EMBEDDING_DIM}, llegó {len(vec_list)}",
        )

    return vec_list

# Services
async def index_wine(session: AsyncSession, wine: WineIndexRequest) -> WineIndexResponse:
    """
    Indexa (crea) un wine review:
    - genera embedding de description
    - guarda en winereviews.description_vector (vector(512))
    """
    # si no trae uid se genera 
    uid = wine.uid if wine.uid is not None else await wine_crud.get_next_uid(session)

    try:
        embedding = _embed_text(wine.description)

        obj = await wine_crud.create_wine_review(
            session,
            uid=uid,
            country=wine.country,
            description=wine.description,
            designation=wine.designation,
            points=wine.points,
            price=wine.price,
            province=wine.province,
            region=wine.region,
            variety=wine.variety,
            embedding=embedding,
        )

        return WineIndexResponse.model_validate(obj)

    except IntegrityError as e:
        # uid duplicado
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Ya existe un registro con uid={uid}.",
        ) from e


async def search_wine(session: AsyncSession, query: str, k: int) -> WineSearchResponse:
    """
    Búsqueda semántica:
    - embedding(query)
    - ORDER BY description_vector <=> query_embedding LIMIT k
    """
    q_emb = _embed_text(query)
    rows: List[Dict[str, Any]] = await wine_crud.semantic_search(
        session,
        query_embedding=q_emb,
        k=k,
    )

    results = []
    for r in rows:
        d = float(r["distance"])
        results.append(
            WineSearchItem(
                uid=r["uid"],
                country=r.get("country"),
                description=r.get("description"),
                designation=r.get("designation"),
                points=r.get("points"),
                price=r.get("price"),
                province=r.get("province"),
                region=r.get("region"),
                variety=r.get("variety"),
                distance=d,
                similarity=1.0 - d,
            )
        )

    return WineSearchResponse(query=query, k=k, results=results)
