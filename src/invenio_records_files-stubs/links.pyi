# Written by rpte-stubs. Put changes into stubs.toml, not here. f84de1b44020da9e
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record as _Record
from invenio_records_rest import current_records_rest as current_records_rest

from .api import Record as Record

def default_bucket_link_factory(pid: PersistentIdentifier) -> str | None: ...
def default_record_files_links_factory(
    pid: PersistentIdentifier, record: _Record | None = None, **kwargs: Any
) -> dict[str, str]: ...
