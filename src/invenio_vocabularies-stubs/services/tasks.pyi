# Written by rpte-stubs. Put changes into stubs.toml, not here. 4cf430c8eed67773
from typing import Any

from celery import shared_task

@shared_task(ignore_result=True)
def process_datastream(config: dict[str, list[dict[str, Any]]]) -> None: ...
