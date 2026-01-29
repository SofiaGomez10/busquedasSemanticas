# Wine Reviews API - Búsqueda Semántica 

Una API REST construida con **FastAPI** que permite realizar búsquedas semánticas en reseñas de vinos, utilizando técnicas avanzadas de procesamiento de lenguaje natural.

##  Descripción General

Esta aplicación proporciona una interfaz para buscar y gestionar información sobre vinos a través de búsquedas semánticas. El sistema utiliza análisis de similitud coseno y búsquedas semánticas para encontrar vinos relevantes basándose en descripciones textuales.

##  Estructura del Proyecto

```
app/
├── main.py                          # Punto de entrada de la aplicación
├── __init__.py                      # Inicialización del paquete
├── wine-reviews-1K.csv             # Dataset con 1000 reseñas de vinos
├── api/                            # Endpoints de la API
│   └── v1/
│       ├── api.py                  # Configuración de rutas v1
│       └── routes/
│           └── wine.py             # Endpoints relacionados con vinos
├── core/                           # Configuración centralizada
│   └── config.py                   # Configuración de la aplicación
├── crud/                           # Operaciones de base de datos
│   └── wine.py                     # CRUD para entidad Wine
├── db/                             # Configuración de base de datos
│   └── database.py                 # Conexión y configuración DB
├── models/                         # Modelos de base de datos (SQLAlchemy)
│   └── wine.py                     # Modelo ORM para vinos
├── schemas/                        # Esquemas Pydantic (validación)
│   └── wine.py                     # Esquema de vino para requests/responses
├── services/                       # Lógica de negocio
│   └── wine.py                     # Servicios relacionados con vinos
├── scripts/                        # Scripts de utilidad
│   └── load_csv.py                 # Script para cargar datos CSV
└── Notebooks/
    ├── BúsquedasSemánticas.ipynb   # Análisis de búsquedas semánticas
    ├── DistanciaCoseno.ipynb       # Cálculo de similitud coseno
    └── EjemploSimilitud.ipynb      # Ejemplos de similitud
```

##  Inicialización Rápida

### Requisitos Previos
- Python 3.8+
- pip o conda
- Base de datos compatible (según configuración)

### Instalación

1. **Clonar o descargar el proyecto**
```bash
cd app
```

2. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

3. **Configurar variables de entorno**
   - Editar `core/config.py` con la configuración necesaria

4. **Cargar datos iniciales** (opcional)
```bash
python scripts/load_csv.py
```

### Ejecutar la Aplicación

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

La API estará disponible en: `http://localhost:8000`

##  Documentación Interactiva

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

##  Configuración (core/config.py)

La aplicación utiliza una configuración centralizada que incluye:
- `APP_NAME`: Nombre de la aplicación
- `APP_VERSION`: Versión actual
- `ALLOWED_ORIGINS`: Orígenes permitidos para CORS
- Configuración de base de datos
- Otros parámetros de la aplicación

##  Endpoints Principales

### Vinos (v1)
- `GET /api/v1/wines/` - Obtener lista de vinos
- `GET /api/v1/wines/{id}` - Obtener detalles de un vino
- `POST /api/v1/wines/search` - Búsqueda semántica de vinos
- `POST /api/v1/wines/` - Crear un nuevo vino
- `PUT /api/v1/wines/{id}` - Actualizar vino
- `DELETE /api/v1/wines/{id}` - Eliminar vino

*Nota: Los endpoints exactos dependen de la implementación en `api/v1/routes/wine.py`*

##  Seguridad

### CORS (Cross-Origin Resource Sharing)
- Orígenes permitidos configurados en `core/config.py`
- Credentials habilitadas
- Todos los métodos HTTP permitidos
- Todos los headers permitidos

##  Modelos de Datos

### Wine (Vino)
Estructura principal para almacenar información de vinos:
- ID único
- Nombre
- Descripción
- Puntuación/Calificación
- País de origen
- Precio
- Variedad
- Otros atributos específicos

*Ver `models/wine.py` para estructura exacta de BD*
*Ver `schemas/wine.py` para validación de datos*

##  Búsqueda Semántica

El proyecto incluye notebooks con análisis detallado:

1. **BúsquedasSemánticas.ipynb** - Implementación de búsquedas basadas en significado
2. **DistanciaCoseno.ipynb** - Cálculo de similitud mediante distancia coseno
3. **EjemploSimilitud.ipynb** - Casos de uso y ejemplos prácticos

##  Dependencias Principales

- `fastapi` - Framework web moderno
- `sqlalchemy` - ORM para base de datos
- `pydantic` - Validación de datos
- `uvicorn` - Servidor ASGI
- `python-multipart` - Manejo de formularios
- Dependencias de ML/NLP (sklearn, numpy, etc.)

##  Scripts Disponibles

### load_csv.py
Carga datos desde `wine-reviews-1K.csv` a la base de datos.

```bash
python scripts/load_csv.py
```

##  Desarrollo

### Estructura por Capas

- **API Layer** (`api/`) - Endpoints HTTP
- **Service Layer** (`services/`) - Lógica de negocio
- **CRUD Layer** (`crud/`) - Acceso a datos
- **DB Layer** (`db/`) - Conexión a BD
- **Model Layer** (`models/`) - Esquema de BD (SQLAlchemy)
- **Schema Layer** (`schemas/`) - Validación (Pydantic)

### Agregar un Nuevo Endpoint

1. Crear/editar route en `api/v1/routes/`
2. Implementar servicio en `services/`
3. Crear CRUD operations en `crud/`
4. Definir schema en `schemas/`

##  Troubleshooting

### Puerto 8000 en uso
```bash
uvicorn main:app --reload --port 8001
```

### Problemas de CORS
Verificar configuración en `core/config.py` - `ALLOWED_ORIGINS`

### Base de datos no encontrada
Ejecutar `scripts/load_csv.py` para cargar datos iniciales

##  Licencia

[Especificar licencia]


