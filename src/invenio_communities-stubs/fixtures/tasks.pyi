# Written by rpte-stubs. Put changes into stubs.toml, not here. 65399857818a444e
from typing import Any

from celery import shared_task
from invenio_access.permissions import system_identity as system_identity
from invenio_db import db as db
from invenio_pidstore.errors import (
    PIDAlreadyExists as PIDAlreadyExists,
    PIDDeletedError as PIDDeletedError,
    PIDDoesNotExistError as PIDDoesNotExistError,
)
from invenio_records_resources.services.uow import RecordIndexOp as RecordIndexOp, unit_of_work as unit_of_work
from invenio_search.engine import dsl as dsl

from ..proxies import current_communities as current_communities

@shared_task
def create_demo_community(data: dict[str, Any], logo_path: str | None = None, feature: bool = False) -> None: ...
@shared_task
def reindex_featured_entries() -> None: ...
