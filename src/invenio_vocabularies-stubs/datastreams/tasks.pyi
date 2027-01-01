# Written by rpte-stubs. Put changes into stubs.toml, not here. 2bace79bd35acaf4
from typing import Any

from celery import shared_task

@shared_task(ignore_result=True)
def write_entry(writer_config: dict[str, Any], entry: dict[str, Any], subtask_run_id: str | None = None) -> None: ...
@shared_task(ignore_result=True)
def write_many_entry(
    writer_config: dict[str, Any], entries: list[dict[str, list[dict[str, int]]]], subtask_run_id: str | None = None
) -> None: ...
