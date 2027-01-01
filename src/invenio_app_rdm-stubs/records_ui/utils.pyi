# Written by rpte-stubs. Put changes into stubs.toml, not here. abac70c6ecb1fc21
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_pidstore.models import PersistentIdentifier
from invenio_rdm_records.proxies import current_rdm_records_storage_service as current_rdm_records_storage_service
from invenio_rdm_records.records.api import RDMDraft, RDMRecord as RDMRecord
from invenio_rdm_records.requests.record_deletion import RecordDeletion as RecordDeletion
from invenio_rdm_records.services.config import (
    FileModificationPolicyEvaluator as FileModificationPolicyEvaluator,
    QuotaIncreasePolicyEvaluator as QuotaIncreasePolicyEvaluator,
    RDMRecordDeletionPolicy as RDMRecordDeletionPolicy,
)
from invenio_records.api import Record
from invenio_records.dictutils import dict_set as dict_set
from invenio_records.errors import MissingModelError as MissingModelError
from invenio_records_files.api import FileObject as FileObject
from invenio_records_resources.services.records.results import RecordItem
from invenio_requests.proxies import current_requests_service as current_requests_service
from invenio_search.api import dsl as dsl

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
