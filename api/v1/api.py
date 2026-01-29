from fastapi import APIRouter

# Importa el enrutador específico del módulo wine
from api.v1.routes import wine

# Crea un enrutador principal para la v1
api_router_v1 = APIRouter()

# Incluye el enrutador de wine bajo el prefijo /wine
# Todas las rutas en wine.router ahora comenzarán con /wine
# y estarán agrupadas bajo la etiqueta "Wine" en la documentación.
api_router_v1.include_router(wine.router, prefix="/wine", tags=["Wine"])
