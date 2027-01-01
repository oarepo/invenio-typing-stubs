# Written by rpte-stubs. Put changes into stubs.toml, not here. e2429023f6afdec6
from typing import Any

from celery import shared_task
from invenio_jobs.errors import TaskExecutionPartialError as TaskExecutionPartialError

from ..datastreams.errors import IncompleteReadError as IncompleteReadError
from ..datastreams.factories import DataStreamFactory as DataStreamFactory

@shared_task(ignore_result=True)
def process_datastream(config: dict[str, list[dict[str, Any]]]) -> None: ...
