# Written by rpte-stubs. Put changes into stubs.toml, not here. 8f6de2b99a7f142e
from typing import Any

from celery import shared_task

StatsEventTask: dict[str, Any]
StatsAggregationTask: dict[str, Any]

@shared_task
def process_events(event_types: list[str]) -> list[tuple[str, tuple[int, int]]]: ...
@shared_task
def aggregate_events(
    aggregations: list[str], start_date: str | None = None, end_date: str | None = None, update_bookmark: bool = True
) -> list[list[tuple[int, int]] | None]: ...
