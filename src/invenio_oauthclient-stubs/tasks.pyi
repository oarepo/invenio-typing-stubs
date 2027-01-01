# Written by rpte-stubs. Put changes into stubs.toml, not here. 0a8b18107e42a0d1
from celery import shared_task

from .handlers.utils import create_or_update_roles as create_or_update_roles

@shared_task
def create_or_update_roles_task(groups: list[dict[str, str]]) -> None: ...
