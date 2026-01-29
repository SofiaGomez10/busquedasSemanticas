from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List


# Base (campos comunes)
class WineBase(BaseModel):
    country: Optional[str] = Field(default=None, max_length=255)
    description: str = Field(..., min_length=1, max_length=2000)
    designation: Optional[str] = Field(default=None, max_length=255)
    points: Optional[int] = None
    price: Optional[float] = None
    province: Optional[str] = Field(default=None, max_length=255)
    region: Optional[str] = Field(default=None, max_length=255)
    variety: Optional[str] = Field(default=None, max_length=255)



# Crear / Indexar
class WineIndexRequest(WineBase):
    uid: Optional[int] = Field(
        default=None,
        description="ID del registro (uid). Preferible enviarlo al cargar CSV. Si no se envía, se genera."
    )


class WineIndexResponse(WineBase):
    uid: int

    model_config = ConfigDict(from_attributes=True)


# Busqueda semantica

class WineSearchRequest(BaseModel):
    query: str = Field(..., min_length=1)
    k: int = Field(default=5, ge=1, le=50)


class WineSearchItem(WineIndexResponse):
    distance: float = Field(..., description="Cosine distance (menor es mejor)")
    similarity: float = Field(..., description="1 - distance (mayor es mejor)")


class WineSearchResponse(BaseModel):
    query: str
    k: int
    results: List[WineSearchItem]
