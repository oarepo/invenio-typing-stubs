# Written by rpte-stubs. Put changes into stubs.toml, not here. f429c5ad045968ca
from celery import shared_task

@shared_task(ignore_result=True)
def reindex_groups(group_ids: list[str]) -> None: ...
@shared_task(ignore_result=True)
def unindex_groups(group_ids: list[str]) -> None: ...
