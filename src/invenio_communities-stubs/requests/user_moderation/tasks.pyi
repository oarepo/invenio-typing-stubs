# Written by rpte-stubs. Put changes into stubs.toml, not here. 9bb86f69d84abd8f
from typing import Any

from celery import shared_task
from invenio_access.permissions import system_identity as system_identity
from invenio_communities.errors import DeletionStatusError as DeletionStatusError
from invenio_communities.proxies import current_communities as current_communities

@shared_task(ignore_result=True)
def delete_community(community_id: str, tombstone_data: dict[str, Any]) -> None: ...
@shared_task(ignore_result=True)
def restore_community(community_id: str) -> None: ...
