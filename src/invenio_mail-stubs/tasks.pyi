# Written by rpte-stubs. Put changes into stubs.toml, not here. a207e2a6ca5f8ace
from typing import Any

from celery import shared_task
from celery.app.task import Task
from celery.result import EagerResult
from flask_mail import Message

from .errors import AttachmentOversizeException as AttachmentOversizeException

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
