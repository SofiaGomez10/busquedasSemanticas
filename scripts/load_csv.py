import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

from dotenv import load_dotenv
load_dotenv(ROOT / ".env")

from sqlalchemy.ext.asyncio import AsyncSession

from db.database import AsyncSessionLocal
from schemas.wine import WineIndexRequest
from services import wine as wine_service


CSV_PATH_DEFAULT = str(ROOT / "wine-reviews-1K.csv")


def safe_int(x):
    try:
        return int(x) if x not in (None, "", "null") else None
    except:
        return None


def safe_float(x):
    try:
        return float(x) if x not in (None, "", "null") else None
    except:
        return None


async def main(csv_path: str = CSV_PATH_DEFAULT, limit: int | None = None):
    print(f" Cargando CSV: {csv_path}")

    inserted = 0
    failed = 0

    async with AsyncSessionLocal() as db:  # AsyncSession
        with open(csv_path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)

            for i, row in enumerate(reader, start=1):
                if limit is not None and inserted >= limit:
                    break

                payload = WineIndexRequest(
                    uid=safe_int(row.get("num")),           # uid <- num
                    country=row.get("country") or None,
                    description=(row.get("description") or "").strip(),
                    designation=row.get("designation") or None,
                    points=safe_int(row.get("points")),
                    price=safe_float(row.get("price")),
                    province=row.get("province") or None,
                    region=row.get("region1") or None,      # region <- region1
                    variety=row.get("variety") or None,
                )

                if not payload.description:
                    failed += 1
                    print(f" Fila {i}: description vacía. Se omite.")
                    continue

                try:
                    await wine_service.index_wine(db, payload)
                    inserted += 1
                    if inserted % 50 == 0:
                        print(f" Insertados: {inserted}")
                except Exception as e:
                    # Importante: si algo falla, revertimos esa operación
                    await db.rollback()
                    failed += 1
                    print(f" Fila {i} (uid={payload.uid}): {e}")

    print(f"\n Listo. Insertados={inserted} | Fallidos={failed}")


if __name__ == "__main__":
    # Uso:
    # python -m scripts.load_csv
    # python -m scripts.load_csv wine-reviews-1K.csv
    # python -m scripts.load_csv wine-reviews-1K.csv 200
    import asyncio

    path = sys.argv[1] if len(sys.argv) >= 2 else CSV_PATH_DEFAULT
    lim = int(sys.argv[2]) if len(sys.argv) >= 3 else None
    asyncio.run(main(path, lim))
