# Written by rpte-stubs. Put changes into stubs.toml, not here. b181879b9d95622b
from typing import Any

from celery import shared_task
from invenio_access.permissions import system_identity as system_identity
from invenio_jobs.logging.jobs import EMPTY_JOB_CTX as EMPTY_JOB_CTX, job_context as job_context
from invenio_jobs.proxies import current_runs_service as current_runs_service

from ..datastreams import StreamEntry as StreamEntry
from ..datastreams.factories import WriterFactory as WriterFactory

@shared_task(ignore_result=True)
def write_entry(writer_config: dict[str, Any], entry: dict[str, Any], subtask_run_id: str | None = None) -> None: ...
@shared_task(ignore_result=True)
def write_many_entry(
    writer_config: dict[str, Any], entries: list[dict[str, list[dict[str, int]]]], subtask_run_id: str | None = None
) -> None: ...
