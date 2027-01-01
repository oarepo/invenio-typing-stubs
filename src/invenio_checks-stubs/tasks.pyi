# Written by rpte-stubs. Put changes into stubs.toml, not here. 6398098c7fe59bd1
from celery import shared_task
from celery.app.task import Task

@shared_task(bind=True, max_retries=3, soft_time_limit=120, time_limit=180)
def run_check_async(self: Task, check_run_id: str) -> str: ...
@shared_task
def cleanup_stale_check_runs() -> None: ...
