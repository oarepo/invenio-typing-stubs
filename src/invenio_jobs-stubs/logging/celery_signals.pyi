# Written by rpte-stubs. Put changes into stubs.toml, not here. bb38d3a2b31fb4a4
from typing import Any

from celery import signals
from flask_celeryext.app import AppContextTask

from .jobs import EMPTY_JOB_CTX as EMPTY_JOB_CTX, job_context as job_context

@signals.before_task_publish.connect
def capture_context(
    sender: str | None = None,
    headers: dict[str, Any] | None = None,
    body: tuple[
        list[tuple[str, str]] | tuple[dict[str, Any] | int | list[int | str] | str | None, ...],
        dict[str, Any],
        dict[str, None],
    ]
    | None = None,
    **kwargs: Any,
) -> None: ...
@signals.task_prerun.connect
def restore_context(task: AppContextTask | None = None, **kwargs: Any) -> None: ...
@signals.task_postrun.connect
def cleanup_context(task: AppContextTask | None = None, **kwargs: Any) -> None: ...
