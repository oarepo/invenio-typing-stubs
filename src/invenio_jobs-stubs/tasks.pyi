# Written by rpte-stubs. Put changes into stubs.toml, not here. b15746f1d4e28cb7
from typing import Any

from celery import shared_task
from celery.app.task import Task
from invenio_db import db as db
from invenio_jobs.errors import (
    TaskExecutionError as TaskExecutionError,
    TaskExecutionPartialError as TaskExecutionPartialError,
)
from invenio_jobs.logging.jobs import set_job_context as set_job_context
from invenio_jobs.models import Run as Run, RunStatusEnum as RunStatusEnum
from invenio_jobs.proxies import current_jobs as current_jobs
from invenio_jobs.utils import send_run_notification as send_run_notification

def update_run(run: Run, **kwargs: Any) -> None: ...
@shared_task(bind=True, ignore_result=True)
def execute_run(self: Task, run_id: str, identity_id: int | str, kwargs: dict[str, Any] | None = None) -> None: ...
