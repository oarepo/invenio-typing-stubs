# Written by rpte-stubs. Put changes into stubs.toml, not here. 6a6575b0e22edaa5
from typing import Any

from celery import shared_task
from celery.app.task import Task
from invenio_jobs.models import Run

def update_run(run: Run, **kwargs: Any) -> None: ...
@shared_task(bind=True, ignore_result=True)
def execute_run(self: Task, run_id: str, identity_id: int | str, kwargs: dict[str, Any] | None = None) -> None: ...
