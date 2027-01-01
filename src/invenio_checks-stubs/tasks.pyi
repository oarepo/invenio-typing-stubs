# Written by rpte-stubs. Put changes into stubs.toml, not here. a55aa5fde4de1768
from celery import shared_task
from celery.app.task import Task
from invenio_db import db as db
from invenio_records_resources.services.uow import UnitOfWork as UnitOfWork

from .models import CheckRun as CheckRun, CheckRunStatus as CheckRunStatus

@shared_task(bind=True, max_retries=3, soft_time_limit=120, time_limit=180)
def run_check_async(self: Task, check_run_id: str) -> str: ...
@shared_task
def cleanup_stale_check_runs() -> None: ...
