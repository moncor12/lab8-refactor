from __future__ import annotations

from app.models import AggregateSummary, WellRecord


def build_clean(raw: list[dict[str, object]]) -> list[WellRecord]:
    """Строит список только валидных записей."""
    from app.validators import validate_record

    clean: list[WellRecord] = []
    for row in raw:
        validated = validate_record(row)
        if validated is not None:
            clean.append(validated)
    return clean


def summarize(records: list[WellRecord]) -> AggregateSummary:
    """Считает количество, суммарный дебит и среднюю обводнённость."""
    if not records:
        return {"count": 0, "total_debit": 0.0, "avg_water": 0.0}

    total_debit = sum(r["debit"] for r in records)
    total_water = sum(r["water"] for r in records)
    count = len(records)
    avg_water = total_water / count
    return {"count": count, "total_debit": total_debit, "avg_water": avg_water}
