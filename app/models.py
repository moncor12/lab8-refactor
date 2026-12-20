from __future__ import annotations

from typing import TypedDict

RawRecord = dict[str, object]
"""Сырая запись замера до валидации."""


class WellRecord(TypedDict):
    """Проверенная запись скважины."""

    well: str
    debit: float
    water: float


class AggregateSummary(TypedDict):
    """Сводка по очищенным замерам."""

    count: int
    total_debit: float
    avg_water: float
