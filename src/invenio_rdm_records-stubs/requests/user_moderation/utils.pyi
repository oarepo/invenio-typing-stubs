# Written by rpte-stubs. Put changes into stubs.toml, not here. 94414045a86a793a
from collections.abc import Iterator

from invenio_db import db as db
from invenio_rdm_records.records.systemfields.deletion_status import RecordDeletionStatusEnum
from invenio_search.api import RecordsSearchV2 as RecordsSearchV2

from ...proxies import current_rdm_records_service as current_rdm_records_service

def get_user_records(
    user_id: str, from_db: bool = False, status: list[RecordDeletionStatusEnum] | None = None
) -> Iterator[str]: ...
