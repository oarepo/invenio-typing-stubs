# Written by rpte-stubs. Put changes into stubs.toml, not here. 63cd5223ede9b981
from celery import shared_task
from invenio_db import db as db

from .models import AccessRequestToken as AccessRequestToken

@shared_task
def clean_expired_request_access_tokens() -> None: ...
