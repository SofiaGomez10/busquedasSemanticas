from sqlalchemy import Column, Integer, String, Float
from pgvector.sqlalchemy import Vector

from db.database import Base
from core.config import settings


class WineReview(Base):
    """
    Modelo ORM para la tabla obligatoria: winereviews
    """
    __tablename__ = "winereviews"

    uid = Column(Integer, primary_key=True, index=True, autoincrement=False)

    country = Column(String(255), nullable=True)
    description = Column(String(2000), nullable=True)
    designation = Column(String(255), nullable=True)

    points = Column(Integer, nullable=True)
    price = Column(Float, nullable=True)

    province = Column(String(255), nullable=True)
    region = Column(String(255), nullable=True)
    variety = Column(String(255), nullable=True)

    # pgvector (512)
    description_vector = Column(Vector(settings.EMBEDDING_DIM), nullable=True)
