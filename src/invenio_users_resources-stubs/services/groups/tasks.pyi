# Written by rpte-stubs. Put changes into stubs.toml, not here. d794d2958a02ebd9
from celery import shared_task
from invenio_search.engine import search as search

from ...proxies import current_groups_service as current_groups_service
from ...records.api import GroupAggregate as GroupAggregate

@shared_task(ignore_result=True)
def reindex_groups(group_ids: list[str]) -> None: ...
@shared_task(ignore_result=True)
def unindex_groups(group_ids: list[str]) -> None: ...
