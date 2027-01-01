# Written by rpte-stubs. Put changes into stubs.toml, not here. da00ff8220b406b7
from collections.abc import Generator

from invenio_rdm_records.records.systemfields.deletion_status import RecordDeletionStatusEnum

def get_user_records(
    user_id: str, from_db: bool = False, status: list[RecordDeletionStatusEnum] | None = None
) -> Generator[str, None, None]: ...
