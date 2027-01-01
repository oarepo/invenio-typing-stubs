# Written by rpte-stubs. Put changes into stubs.toml, not here. 2b5d368b29bd01d3
from typing import Any

from celery import shared_task
from invenio_access.permissions import system_identity as system_identity
from invenio_rdm_records.proxies import current_rdm_records_service as current_rdm_records_service
from invenio_rdm_records.records.systemfields.deletion_status import (
    RecordDeletionStatusEnum as RecordDeletionStatusEnum,
)
from invenio_rdm_records.services.errors import DeletionStatusException as DeletionStatusException
from invenio_users_resources.records.api import UserAggregate as UserAggregate

from .utils import get_user_records as get_user_records

@shared_task(ignore_result=True)
def user_block_cleanup(user_id: str, tombstone_data: dict[str, Any]) -> None: ...
@shared_task(ignore_result=True)
def user_restore_cleanup(user_id: str) -> None: ...
@shared_task(ignore_result=True)
def delete_record(recid: str, tombstone_data: dict[str, Any]) -> None: ...
@shared_task(ignore_result=True)
def restore_record(recid: str) -> None: ...
