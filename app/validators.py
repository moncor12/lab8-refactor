from __future__ import annotations

from app.models import RawRecord, WellRecord


def is_number(value: object) -> bool:
    """Проверяет, что значение является числом (int или float)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def validate_record(row: RawRecord) -> WellRecord | None:
    """Возвращает проверенную запись или None, если запись невалидна."""
    debit = row.get("debit")
    water = row.get("water")
    well = row.get("well")

    if not isinstance(well, str) or not well.strip():
        return None
    if not is_number(debit) or debit < 0:
        return None
    if not is_number(water) or not (0 <= water <= 100):
        return None

    return {"well": well, "debit": float(debit), "water": float(water)}
