# Written by rpte-stubs. Put changes into stubs.toml, not here. fd15d5db8bea9662
from celery import shared_task

@shared_task
def check_expired_requests() -> None: ...
@shared_task(ignore_result=True)
def request_moderation(user_id: int) -> None: ...
