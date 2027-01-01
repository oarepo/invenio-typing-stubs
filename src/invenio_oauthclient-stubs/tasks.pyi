# Written by rpte-stubs. Put changes into stubs.toml, not here. d75d5ed2d57db227
from celery import shared_task

@shared_task
def create_or_update_roles_task(groups: list[dict[str, str]]) -> None: ...
