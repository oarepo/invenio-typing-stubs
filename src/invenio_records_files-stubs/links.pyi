# Written by rpte-stubs. Put changes into stubs.toml, not here. 5ef7b038003206c8
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record as _Record

def default_bucket_link_factory(pid: PersistentIdentifier) -> str | None: ...
def default_record_files_links_factory(
    pid: PersistentIdentifier, record: _Record | None = None, **kwargs: Any
) -> dict[str, str]: ...
