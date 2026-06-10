from datetime import datetime
from typing import Any, Dict, Optional


def serialize_model(obj: Any) -> Dict:
    result = {}
    for column in obj.__table__.columns:
        value = getattr(obj, column.name)
        if isinstance(value, datetime):
            result[column.name] = value.isoformat()
        else:
            result[column.name] = value
    return result


def generate_code(prefix: str, sequence: int) -> str:
    year = datetime.utcnow().year
    return f"{prefix}-{year}-{sequence:04d}"


def parse_date_range(start: Optional[str], end: Optional[str]) -> tuple:
    start_date = datetime.fromisoformat(start) if start else None
    end_date = datetime.fromisoformat(end) if end else None
    return start_date, end_date
