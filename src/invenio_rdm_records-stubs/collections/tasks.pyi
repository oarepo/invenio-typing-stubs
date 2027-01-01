# Written by rpte-stubs. Put changes into stubs.toml, not here. 80e535bf0d39d478
from celery import shared_task
from invenio_access.permissions import system_identity as system_identity
from invenio_db import db as db

from ..proxies import current_community_collections_service as current_community_collections_service

@shared_task(ignore_result=True)
def update_collections_size() -> None: ...
