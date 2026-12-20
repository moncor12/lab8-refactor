from __future__ import annotations

from app.models import AggregateSummary


def format_report(summary: AggregateSummary) -> str:
    """Формирует текстовый отчёт по сводке."""
    return (
        f"Скважин после очистки: {summary['count']}\n"
        f"Суммарный дебит: {summary['total_debit']} м3/сут\n"
        f"Средняя обводнённость: {summary['avg_water']:.2f} %"
    )


def print_report(summary: AggregateSummary) -> None:
    """Печатает отчёт в консоль."""
    print(format_report(summary))
