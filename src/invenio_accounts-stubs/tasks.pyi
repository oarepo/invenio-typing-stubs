# Written by rpte-stubs. Put changes into stubs.toml, not here. b94cf0c1269c3ac1
from typing import Any

from celery import shared_task
from invenio_db import db as db

from .models import (
    Domain as Domain,
    LoginInformation as LoginInformation,
    SessionActivity as SessionActivity,
    User as User,
)
from .sessions import delete_session as delete_session

@shared_task
def send_security_email(data: dict[str, Any]) -> None: ...
@shared_task
def clean_session_table() -> None: ...
@shared_task
def delete_ips() -> None: ...
@shared_task
def update_domain_status() -> None: ...
