# Written by rpte-stubs. Put changes into stubs.toml, not here. 1177f719dc5a8a45
from celery import shared_task

@shared_task
def clean_expired_request_access_tokens() -> None: ...
