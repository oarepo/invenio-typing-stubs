# Written by rpte-stubs. Put changes into stubs.toml, not here. f84e88d21915c821
from typing import Any

from celery import shared_task
from celery.app.task import Task
from celery.result import EagerResult
from flask_mail import Message

def send_email_with_attachments(
    data: dict[str, Any], attachments: list[dict[str, str]] | None = None
) -> EagerResult: ...
@shared_task(bind=True)
def send_email(self: Task, data: dict[str, Any]) -> None: ...
@shared_task(bind=True)
def _send_email_with_attachments(
    self: Task, data: dict[str, Any], attachments: list[dict[str, str]] | None = None
) -> None: ...
def _send(msg: Message, task: Task, original: Any) -> None: ...
