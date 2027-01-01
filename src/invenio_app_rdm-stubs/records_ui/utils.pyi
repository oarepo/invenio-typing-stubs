# Written by rpte-stubs. Put changes into stubs.toml, not here. d9f8819a08837ad3
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_pidstore.models import PersistentIdentifier
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_records.api import Record
from invenio_records_files.api import FileObject
from invenio_records_resources.services.records.results import RecordItem

def previewer_record_file_factory(
    pid: PersistentIdentifier, record: Record, filename: str | None
) -> FileObject | None: ...
def set_default_value(
    record_dict: dict[str, Any],
    value: Callable[[], Incomplete] | list[dict[str, str]] | str,
    path: str,
    default_prefix: str = "metadata",
) -> None: ...
def get_external_resources(record: RecordItem | None) -> list[dict[str, dict[str, str | None] | str | None]]: ...
def dump_external_resource(
    url: str,
    title: str,
    section: str,
    icon: str | None = None,
    subtitle: str | None = None,
    template: str | None = None,
) -> dict[str, dict[str, str | None] | str | None]: ...
def get_existing_deletion_request(record_id: str) -> str | None: ...
def evaluate_record_deletion(record: RDMRecord, identity: Identity) -> dict[str, bool | None]: ...
def evaluate_file_modification(record: RDMRecord, identity: Identity) -> dict[str, bool]: ...
def evaluate_quota_increase(record: RDMDraft | None, identity: Identity) -> dict[str, bool]: ...
